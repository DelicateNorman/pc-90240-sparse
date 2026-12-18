"""Separate coefficient and numerical tests. Gaussian factors cancel in the identities."""

from decimal import Decimal as D, localcontext
from math import factorial
from fractions import Fraction as F


def mul(a, b):
    x, y = a
    s, t = b
    return x * s - y * t, x * t + y * s


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def scale(k, a):
    return k * a[0], k * a[1]


def test(z):
    # Suppress exp(-|z|^2/2); e[z] is exp(z Z), w is (Z - conj(z)) e[z].
    bar = z[0], -z[1]
    size = mul(bar, z)[0]
    e = [(F(1), F(0))]
    for j in range(1, 81):
        e.append(scale(F(1, j), mul(z, e[-1])))
    w = [add(e[j-1] if j else (0, 0), scale(-1, mul(bar, a))) for j, a in enumerate(e)]
    for n in range(80):
        # The anticommutator paired with number monomial Z^n, conjugated.
        f = scale(factorial(n), e[n])
        d = scale(factorial(n + 1), w[n + 1])
        assert scale(2 * n, f) == add(scale(2 * size - 2, f), scale(2, d))
        assert scale(2 * n, f) != add(scale(2 * size, f), scale(2, d))
        # J is integration in the monomial representation.
        val = scale(F(1, n + 1), e[n])
        assert mul(z, val) == e[n + 1]
        if z != bar:
            assert mul(bar, val) != e[n + 1]
    return 80


def overlap():
    # The vacuum overlap calculated in position space is cosh(t/2)^(-1/2).
    # Its square times cosh(t/2) is 1. Extract coefficients algebraically.
    w = [F(1)]
    for n in range(1, 4):
        rest = sum(w[i] * w[j] / (4**(n-i-j)*factorial(2*(n-i-j)))
                   for i in range(n) for j in range(n) if i+j <= n)
        w.append(-rest/2)
    norms = [(-1)**i * x * factorial(2*i) for i, x in enumerate(w)]
    assert norms == [1, F(1,8), F(28,256), F(1112,4096)]
    print("squared dilation derivative norms", *norms[1:])


def numerical():
    # Sum the radial majorants directly with Decimal. This is a cross-check,
    # not the rigorous rational upper bound.
    with localcontext() as ctx:
        ctx.prec = 65
        for h in map(D, ["10.88", "10.5"]):
            w = 6 * (h - 1) * (-h / 2).exp() + sum(
                6 * h * k**3 * (-3 * h * k**2 / 8).exp() for k in range(2, 22)
            )
            print("h", h, "weighted sum through 21", str(w)[:18])
            assert (w < D(".26")) == (h == D("10.88"))
        r = D(".19")
        val = D("1.2") * (D(".106") + D("1.27") * r**2)
        lip = D("1.2") * D("2.54") * r
        assert val < r and lip < D(".58")
        assert 2 - (1 + 5) * D(".34") * r - D(".006") > D("1.6")
        assert D("1.2") * D("1.2") * (1 - D(".51")**2) * D(".986")**2 > 1


if __name__ == "__main__":
    pts = [(F(4), F(0)), (F(-3, 2), F(7, 2)), (F(1, 7), F(-11, 3))]
    print(sum(test(z) for z in pts), "coefficient tests passed; wrong signs or shifts rejected")
    overlap()
    numerical()
