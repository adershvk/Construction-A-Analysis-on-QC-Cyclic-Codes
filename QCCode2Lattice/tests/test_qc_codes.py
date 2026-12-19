from qccode2lattice import Polynomial, QCCode, analyze_code
def test_index_one_generator():
    c=QCCode([Polynomial([1,1],2)],3,2)
    assert c.length==3 and c.dimension==2
    assert analyze_code(c.generator_matrix,2)["minimum_distance"]==2
def test_index_two_length():
    c=QCCode([[1],[1,1]],3,2)
    assert c.length==6 and len(c.generator_matrix[0])==6
