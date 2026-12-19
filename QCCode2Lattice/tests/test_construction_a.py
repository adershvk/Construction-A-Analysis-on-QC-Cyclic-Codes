from qccode2lattice import construction_a_basis, determinant
def test_construction_a_index():
    b=construction_a_basis([[1,1,0],[0,1,1]],2)
    assert len(b)==3 and determinant(b)==2
