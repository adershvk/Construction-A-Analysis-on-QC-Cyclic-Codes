"""Cross-check package results against SageMath. Run with: sage -python tests/sage_checks.py"""
from sage.all import GF, ZZ, matrix
from qccode2lattice import QCCode, construction_a_basis, determinant, lll_reduce, is_lll_reduced

code = QCCode([[1, 1]], n=3, p=2)
assert code.dimension == matrix(GF(2), code.generator_matrix).rank() == 2

generator = [[1, 1, 0], [0, 1, 1]]
basis = construction_a_basis(generator, 2)
assert determinant(basis) == 2 ** (3 - matrix(GF(2), generator).rank())
assert abs(matrix(ZZ, basis).det()) == determinant(basis)

original = [[105, 821, 404], [307, 142, 219], [700, 211, 517]]
reduced = lll_reduce(original)["reduced_basis"]
assert is_lll_reduced(reduced)
assert abs(matrix(ZZ, original).det()) == abs(matrix(ZZ, reduced).det())
assert abs((matrix(ZZ, reduced) * matrix(ZZ, original).inverse()).det()) == 1
print("SageMath cross-checks passed")
