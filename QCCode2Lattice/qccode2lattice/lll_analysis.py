"""Exact Gram-Schmidt and iteration summaries for LLL traces."""
from fractions import Fraction

def gram_schmidt(basis):
    mu=[]; orth=[]; norms=[]
    for i,row in enumerate(basis):
        v=[Fraction(x) for x in row]; coeff=[Fraction(0) for _ in basis]
        for j in range(i):
            coeff[j]=sum(Fraction(x)*y for x,y in zip(row,orth[j]))/norms[j]
            v=[x-coeff[j]*y for x,y in zip(v,orth[j])]
        coeff[i]=Fraction(1); norm=sum(x*x for x in v)
        if not norm: raise ValueError("basis rows must be independent")
        mu.append(coeff); orth.append(v); norms.append(norm)
    return {"mu":mu,"orthogonal":orth,"squared_norms":norms}

def iteration_statistics(trace):
    counts={}
    for event in trace: counts[event["kind"]]=counts.get(event["kind"],0)+1
    return counts
