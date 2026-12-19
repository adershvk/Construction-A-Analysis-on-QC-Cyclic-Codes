"""Exact integer LLL reduction with optional event trace."""
from fractions import Fraction
from math import prod, sqrt
from .lll_analysis import gram_schmidt

def _frac(x): return x if isinstance(x,Fraction) else Fraction(str(x))
def nearest_integer(x): return (x.numerator*2+x.denominator)//(2*x.denominator) if x>=0 else -nearest_integer(-x)

def lll_reduce(basis, delta=Fraction(3,4), eta=Fraction(1,2), verbose=False, max_steps=None):
    b=[[int(x) for x in row] for row in basis]
    if not b or not b[0] or any(len(r)!=len(b[0]) for r in b): raise ValueError("basis must be a nonempty rectangular matrix")
    delta,eta=_frac(delta),_frac(eta)
    if not Fraction(1,4)<delta<1 or not 0<eta<=Fraction(1,2): raise ValueError("invalid delta or eta")
    trace=[]
    def event(kind,k,**detail): trace.append({"step":len(trace),"kind":kind,"k":k,"basis":[r[:] for r in b],**detail})
    gs=gram_schmidt(b); k=1; steps=0; swaps=reductions=0; event("start",k)
    while k<len(b):
        steps+=1
        if max_steps is not None and steps>max_steps: raise RuntimeError("max_steps exceeded")
        gs=gram_schmidt(b)
        for j in range(k-1,-1,-1):
            q=nearest_integer(gs["mu"][k][j])
            if abs(gs["mu"][k][j])>eta and q:
                b[k]=[x-q*y for x,y in zip(b[k],b[j])]; reductions+=1; event("size_reduce",k,j=j,q=q); gs=gram_schmidt(b)
            elif verbose: event("size_ok",k,j=j)
        lhs=gs["squared_norms"][k]; rhs=(delta-gs["mu"][k][k-1]**2)*gs["squared_norms"][k-1]
        if lhs>=rhs: k+=1
        else: b[k],b[k-1]=b[k-1],b[k]; swaps+=1; event("swap",k); k=max(k-1,1)
    event("done",k)
    return {"reduced_basis":b,"trace":trace,"delta":delta,"eta":eta,"stats":{"swaps":swaps,"size_reductions":reductions,"iterations":steps,"squared_norms":gs["squared_norms"]}}

def is_lll_reduced(basis,delta=Fraction(3,4),eta=Fraction(1,2)):
    gs=gram_schmidt(basis); delta,eta=_frac(delta),_frac(eta)
    return all(abs(gs["mu"][i][j])<=eta for i in range(len(basis)) for j in range(i)) and all(gs["squared_norms"][i]>=(delta-gs["mu"][i][i-1]**2)*gs["squared_norms"][i-1] for i in range(1,len(basis)))
