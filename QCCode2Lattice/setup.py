from setuptools import setup, find_packages

setup(
    name="qccode2lattice",
    version="0.1.0",
    description="Quasi-cyclic codes and Construction A lattices",
    packages=find_packages(),
    install_requires=["sympy>=1.12"],
    python_requires=">=3.9",
)
