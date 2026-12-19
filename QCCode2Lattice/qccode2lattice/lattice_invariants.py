"""Norm, determinant, and basic lattice-quality invariants."""
from math import prod, sqrt
from .lll_analysis import gram_schmidt

def squared_norm(v): return sum(int(x)**2 for x in v)
def euclidean_norm(v): return sqrt(squared_norm(v))
def determinant_volume(basis): return sqrt(float(prod(gram_schmidt(basis)["squared_norms"])))
def orthogonality_defect(basis): return prod(euclidean_norm(r) for r in basis)/determinant_volume(basis)
def hermite_factor(basis):
    n=len(basis); return (euclidean_norm(basis[0])/determinant_volume(basis)**(1/n))**2
def kissing_number(basis, radius_squared=None, limit=1_000_000):
    """Count shortest nonzero vectors by bounded coefficient enumeration (small bases)."""
    n=len(basis)
    if n>12: raise ValueError("kissing number enumeration is limited to rank 12")
    bound=max(1,int(sqrt(min(squared_norm(r) for r in basis))))
    if (2*bound+1)**n>limit: raise ValueError("enumeration limit exceeded")
    best=None; count=0
    from itertools import product
    for c in product(range(-bound,bound+1),repeat=n):
        if not any(c): continue
        v=[sum(c[i]*basis[i][j] for i in range(n)) for j in range(len(basis[0]))]; norm=squared_norm(v)
        if radius_squared is not None and norm==radius_squared: count+=1
        elif radius_squared is None:
            if best is None or norm<best: best,count=norm,1
            elif norm==best: count+=1
    return count
