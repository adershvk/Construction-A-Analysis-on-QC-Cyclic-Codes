# Run with the package installed in the SageMath Python environment.
from qccode2lattice import QCCode
C = QCCode([[1, 0, 1], [1, 1]], n=5, p=2)
print(C)
print("generator matrix:", C.generator_matrix)
