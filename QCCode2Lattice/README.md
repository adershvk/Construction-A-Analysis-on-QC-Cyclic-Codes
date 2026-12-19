# QCCode2Lattice

QCCode2Lattice is a small research package for exploring quasi-cyclic (QC)
linear codes, Construction A lattices, exact integer bases, and LLL reduction.
Matrices use row vectors. Polynomial coefficients are stored from lowest to
highest degree and arithmetic is over a prime field GF(p).

## Install

```bash
python -m pip install -r requirements.txt
python -m pip install -e .
```

SageMath is optional. The core Python package uses SymPy for exact Hermite
normal form and does not require SageMath.

## Tests

From this directory, run the Python checks with

```bash
python tests/run_tests.py
```

For SageMath, run the checks and the independent finite-field and lattice
cross-checks with

```bash
PYTHONPATH=. sage -python tests/run_tests.py
PYTHONPATH=. sage -python tests/sage_checks.py
```

These commands require SymPy in the interpreter being used. The repository's
SageMath workflow runs both checks on changes to this directory.

For optional plots, install Matplotlib in the environment used to call
`qccode2lattice.visualization.plot_length_distribution`.

## Quick start

```python
from qccode2lattice import Polynomial, QCCode, construction_a_basis, lll_reduce

# A binary index-2 QC code of length 10 from one generator block row.
C = QCCode([[1, 0, 1], [1, 1]], n=5, p=2)
print(C, "generator rank:", C.dimension)

# Construction A uses a generator matrix over GF(p).
G = [[1, 1, 0], [0, 1, 1]]
B = construction_a_basis(G, p=2)
result = lll_reduce(B, verbose=True)
print(result["reduced_basis"])
print(result["stats"])
```

`QCCode` accepts either a flat list of polynomial coefficient lists, meaning a
single block row, or a nested matrix of polynomial blocks. For example,
`QCCode([[1], [1, 1]], n=5, p=2)` is an index-2 code with one block row.

## Modules

- `polynomial`: prime-field polynomial arithmetic, quotient remainder, and
  circulant matrices for GF(p)[x]/(x^n - 1).
- `qc_codes`: QC polynomial block matrices and expanded generator matrices.
- `code_analysis`: finite-field rank, weight distribution, and minimum distance.
- `construction_a`: Construction A lattice from a linear code generator matrix.
- `lattice_basis`: exact integer row-lattice basis, HNF, and determinant.
- `lll_reduction`: exact LLL with an optional event trace.
- `lll_analysis`: exact Gram-Schmidt data and trace counts.
- `lattice_invariants`: norm, volume, orthogonality defect, Hermite factor,
  and bounded shortest-vector or kissing-number enumeration.
- `visualization`: optional plotting and comparison helpers.

## SageMath examples

The `examples/` directory contains SageMath snippets for cyclic codes,
index-2 QC codes, Construction A, and LLL. The core package can also be used
from a Sage session after installing it into that Python environment.

## Scope notes

The initial implementation supports prime fields and full-rank Construction A
lattices. Exact code weight enumeration and kissing-number enumeration are
intended for small research examples and have explicit size limits. Composite
moduli and extension fields are not yet supported.
