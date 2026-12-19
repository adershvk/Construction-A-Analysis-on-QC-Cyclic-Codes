"""Construction A from a linear code over a prime field."""
from .lattice_basis import integer_lattice_basis

def construction_a_basis(generator_matrix, p: int):
    """Basis for {x in Z^n : x mod p belongs to C}; row-vector convention."""
    if p < 2: raise ValueError("p must be at least 2")
    if not generator_matrix: raise ValueError("generator matrix must be nonempty")
    n=len(generator_matrix[0])
    if any(len(row)!=n for row in generator_matrix): raise ValueError("ragged generator matrix")
    generators=[[int(x)%p for x in row] for row in generator_matrix]
    generators += [[p*int(i==j) for j in range(n)] for i in range(n)]
    return integer_lattice_basis(generators)
