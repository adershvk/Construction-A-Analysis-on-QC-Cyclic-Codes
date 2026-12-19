from qccode2lattice import lll_reduce
B = [[105, 821, 404], [307, 142, 219], [700, 211, 517]]
result = lll_reduce(B, verbose=True)
print(result["reduced_basis"])
print(result["stats"])
