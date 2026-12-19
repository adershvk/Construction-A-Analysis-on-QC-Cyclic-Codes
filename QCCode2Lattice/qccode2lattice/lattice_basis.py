"""Exact integer lattice bases and determinant calculations."""
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form

def integer_lattice_basis(generators):
    """Canonical row basis for the full-rank integer row lattice generated."""
    if not generators or not generators[0]: raise ValueError("generators must be a nonempty matrix")
    n=len(generators[0])
    if any(len(row)!=n for row in generators): raise ValueError("ragged generator matrix")
    h=hermite_normal_form(Matrix(generators).T)
    if h.rows != n: raise ValueError("generators do not span a full-rank ambient lattice")
    return [[int(h[j,i]) for j in range(n)] for i in range(n)]

def determinant(basis):
    return abs(int(Matrix(basis).det()))

def row_hnf(matrix): return integer_lattice_basis(matrix)
