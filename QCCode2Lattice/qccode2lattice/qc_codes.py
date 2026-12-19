"""Quasi-cyclic linear codes specified by polynomial generator blocks."""
from __future__ import annotations
from .polynomial import Polynomial, circulant_matrix
from .code_analysis import rank_mod


class QCCode:
    """Index-l QC code with generator polynomial blocks (one block per row)."""
    def __init__(self, generators, n: int, p: int = 2):
        n, p = int(n), int(p)
        if n < 1: raise ValueError("n must be positive")
        self.n, self.p = n, p
        generators=list(generators)
        # A flat list is one block row; a nested list of block rows is a
        # general polynomial generator matrix.
        if generators and (isinstance(generators[0], Polynomial) or
                           (isinstance(generators[0], (list, tuple)) and
                           not any(isinstance(x, (list, tuple, Polynomial)) for x in generators[0]))):
            generators=[generators]
        self.generators=[[g if isinstance(g,Polynomial) else Polynomial(g,p) for g in row] for row in generators]
        if not self.generators or any(not row for row in self.generators): raise ValueError("generator matrix must be nonempty")
        if any(g.p != p for row in self.generators for g in row): raise ValueError("field mismatch")
        self.generator_matrix=quasi_cyclic_generator_matrix(self.generators,n,p)
    @property
    def length(self): return self.n * len(self.generators[0])
    @property
    def dimension(self): return rank_mod(self.generator_matrix, self.p)
    def codewords(self, limit: int | None = None):
        q=self.p**self.dimension
        if limit is not None and q > limit: raise ValueError("code is too large to enumerate")
        # Enumerate the span of an independent row basis.
        basis=[]
        for row in self.generator_matrix:
            if rank_mod(basis+[row],self.p)>len(basis): basis.append(row)
        words=[[0]*self.length]
        for row in basis:
            words=[[(a+c*int(b))%self.p for a,b in zip(w,row)] for w in words for c in range(self.p)]
        return words
    def __repr__(self): return f"QCCode(index={len(self.generators[0])}, n={self.n}, p={self.p}, dimension={self.dimension})"


def quasi_cyclic_generator_matrix(blocks, n: int, p: int = 2):
    """Expand a polynomial block generator matrix into a field matrix."""
    rows=[]
    for block_row in blocks:
        expanded=[circulant_matrix(g if isinstance(g,Polynomial) else Polynomial(g,p),n) for g in block_row]
        rows.extend([sum((m[i] for m in expanded),[]) for i in range(n)])
    return rows
