from qccode2lattice import determinant, integer_lattice_basis
def test_hnf_lattice():
    b=integer_lattice_basis([[2,0],[1,3],[4,1]])
    assert determinant(b)==1
