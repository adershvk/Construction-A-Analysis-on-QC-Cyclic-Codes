"""Polynomial arithmetic over prime fields and quotient rings."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


def _prime(p: int) -> int:
    if p < 2 or any(p % d == 0 for d in range(2, int(p**0.5) + 1)):
        raise ValueError("modulus must be prime")
    return p


@dataclass(frozen=True)
class Polynomial:
    """A polynomial with low-degree-first coefficients in GF(p)."""
    coeffs: tuple[int, ...]
    p: int

    def __init__(self, coeffs: Iterable[int] = (), p: int = 2):
        p = _prime(int(p)); values = [int(c) % p for c in coeffs]
        while values and values[-1] == 0: values.pop()
        object.__setattr__(self, "coeffs", tuple(values)); object.__setattr__(self, "p", p)

    @property
    def degree(self) -> int: return len(self.coeffs) - 1
    def __getitem__(self, i: int) -> int: return self.coeffs[i] if 0 <= i < len(self.coeffs) else 0
    def __add__(self, other):
        other = self._coerce(other); return Polynomial((self[i] + other[i] for i in range(max(len(self.coeffs), len(other.coeffs)))), self.p)
    __radd__ = __add__
    def __neg__(self): return Polynomial((-x for x in self.coeffs), self.p)
    def __sub__(self, other): return self + (-self._coerce(other))
    def __mul__(self, other):
        other = self._coerce(other); out = [0] * (len(self.coeffs) + len(other.coeffs) - 1)
        for i,a in enumerate(self.coeffs):
            for j,b in enumerate(other.coeffs): out[i+j] = (out[i+j] + a*b) % self.p
        return Polynomial(out, self.p)
    __rmul__ = __mul__
    def _coerce(self, other):
        if isinstance(other, Polynomial):
            if self.p != other.p: raise ValueError("polynomials use different fields")
            return other
        return Polynomial([int(other)], self.p)
    def divmod(self, divisor: "Polynomial"):
        divisor = self._coerce(divisor)
        if not divisor.coeffs: raise ZeroDivisionError("polynomial division by zero")
        rem = list(self.coeffs); quo = [0] * max(0, len(rem)-len(divisor.coeffs)+1)
        inv = pow(divisor.coeffs[-1], -1, self.p)
        while rem and len(rem) >= len(divisor.coeffs):
            shift=len(rem)-len(divisor.coeffs); factor=rem[-1]*inv % self.p; quo[shift]=factor
            for j,c in enumerate(divisor.coeffs): rem[shift+j]=(rem[shift+j]-factor*c)%self.p
            while rem and rem[-1] == 0: rem.pop()
        return Polynomial(quo,self.p), Polynomial(rem,self.p)
    def __mod__(self, divisor): return self.divmod(divisor)[1]
    def __floordiv__(self, divisor): return self.divmod(divisor)[0]
    def __bool__(self): return bool(self.coeffs)
    def __repr__(self): return f"Polynomial({list(self.coeffs)}, p={self.p})"
    def __str__(self):
        terms=[]
        for i,c in enumerate(self.coeffs):
            if c: terms.append(str(c) if i==0 else ("x" if i==1 else f"x^{i}") if c==1 else f"{c}*x^{i}")
        return " + ".join(reversed(terms)) or "0"


def quotient_reduce(poly: Polynomial, modulus: Polynomial) -> Polynomial:
    """Return the canonical remainder in GF(p)[x]/(modulus)."""
    return poly % modulus


def circulant_matrix(poly: Polynomial, n: int) -> list[list[int]]:
    """Matrix for multiplication by poly in GF(p)[x]/(x^n-1), row convention."""
    if n <= 0: raise ValueError("n must be positive")
    row=[0]*n
    for i,c in enumerate(poly.coeffs): row[i % n]=(row[i % n]+c)%poly.p
    return [[row[(j-i)%n] for j in range(n)] for i in range(n)]
