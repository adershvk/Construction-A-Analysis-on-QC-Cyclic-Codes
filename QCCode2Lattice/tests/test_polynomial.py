from qccode2lattice import Polynomial, circulant_matrix
def test_arithmetic_and_remainder():
    x=Polynomial([0,1],2); f=x*x+x+1
    assert (f % Polynomial([1,0,0,1],2)).coeffs == (1,1,1)
def test_circulant_shape():
    assert circulant_matrix(Polynomial([1,1],2),3)==[[1,1,0],[0,1,1],[1,0,1]]
