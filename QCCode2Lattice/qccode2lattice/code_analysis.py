"""Finite-field rank and code parameter calculations."""
from itertools import product


def rref_mod(matrix, p: int):
    a=[[int(x)%p for x in row] for row in matrix]
    if not a: return [], []
    pivots=[]; r=0
    for c in range(len(a[0])):
        pivot=next((i for i in range(r,len(a)) if a[i][c]),None)
        if pivot is None: continue
        a[r],a[pivot]=a[pivot],a[r]; inv=pow(a[r][c],-1,p); a[r]=[(v*inv)%p for v in a[r]]
        for i in range(len(a)):
            if i!=r and a[i][c]:
                f=a[i][c]; a[i]=[(x-f*y)%p for x,y in zip(a[i],a[r])]
        pivots.append(c); r+=1
        if r==len(a): break
    return a,pivots

def rank_mod(matrix,p): return len(rref_mod(matrix,p)[1])
def weight_distribution(matrix,p,limit=1_000_000):
    if not matrix: return {0:1}
    basis=[]
    for row in matrix:
        candidate=basis+[row]
        if rank_mod(candidate,p)>len(basis): basis.append(row)
    if p**len(basis)>limit: raise ValueError("code too large for exhaustive weight distribution")
    dist={}
    for coeffs in product(range(p),repeat=len(basis)):
        word=[sum(c*row[j] for c,row in zip(coeffs,basis))%p for j in range(len(basis[0]))]
        w=sum(x!=0 for x in word); dist[w]=dist.get(w,0)+1
    return dict(sorted(dist.items()))
def minimum_distance(matrix,p,limit=1_000_000):
    return min((w for w,count in weight_distribution(matrix,p,limit).items() if w),default=0)
def analyze_code(matrix,p,limit=1_000_000):
    d=weight_distribution(matrix,p,limit)
    return {"length":len(matrix[0]) if matrix else 0,"dimension":rank_mod(matrix,p),"minimum_distance":min((w for w,c in d.items() if w),default=0),"weight_distribution":d}
