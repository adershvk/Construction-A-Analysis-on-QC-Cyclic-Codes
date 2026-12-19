from fractions import Fraction
from qccode2lattice import is_lll_reduced, lll_reduce
def test_lll_reduces():
    result=lll_reduce([[105,821,404],[307,142,219],[700,211,517]],verbose=True)
    assert is_lll_reduced(result["reduced_basis"])
    assert result["trace"][0]["kind"]=="start"
    assert result["stats"]["swaps"]>0
def test_gram_schmidt_exact():
    from qccode2lattice import gram_schmidt
    assert gram_schmidt([[1,1],[1,0]])["mu"][1][0]==Fraction(1,2)
