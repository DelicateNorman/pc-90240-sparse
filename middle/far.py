"""Two cosine potentials; all bounds by Arb intervals."""

from flint import arb as R, ctx
from math import factorial

ctx.prec = 160
h0 = R("10.88")


def penalty():
    a = R("8.88")
    assert ((h0 - 6).exp() / (4 * h0)) > R("1.56")
    assert R(".7") * 6 * (-R(3)).exp() + R(".3") * 6 * (-R(6)).exp() < R(".22")
    assert R(".7") - R(".7") ** 2 * R(2) / 3 / R(".89") > R(".3")
    assert R(".3") * (1 - 2 / h0) * R(2).exp() > R("1.56")
    assert 2 * (a - 1) * (-a / 2).exp() + R("1.56") * h0 * (-h0).exp() < R(".3")
    assert 2 * R(22) ** 100 / factorial(100) < R("1e-22")
    coeff = [R(1) / ((n - R(".3")) * factorial(n)) for n in range(2, 100, 2)]
    high, low = R(0), R(1)
    for i in range(22000):
        b = R(i + 1) / 1000
        w = R(i) / 1000
        v = R(0)
        for c in reversed(coeff):
            v = (v + c) * b**2
        g = (-w).exp() * v + R("1e-22")
        high = high.max(g)
        if i >= 8880:
            low = low.min((1 - 1 / w) * (1 - (b - 1) * g))
    print("G maximum, diagonal factor minimum", high.str(9), low.str(9))
    assert high < R(".2") and low > R(".411")
    assert R(".411") - R(".2") * (a - 1) ** 2 / a * (-a / 2).exp() > R(".394")


def region():
    # cosh(t) <= 7/6 follows from the endpoints of (2/3)*(p+.75/p).
    assert R(2) * (h0 - 2) / h0 > R("1.63")
    assert (R(".815") + R(".75") / R(".815")) < R("1.75")
    assert R(".57").cosh() > R(7) / 6
    assert R(".815") / 4 + R(".75") / R(".815") < R("1.14")
    for t in (R(".17"), R(".57")):
        assert t.cosh() - t.sinh() / 2 < R(".93")
    assert R(".815") * R(".07") > R("1.14") / h0 / R(1).exp()
    assert R(".394") * R("3.97") > R("1.56")
    period = 2 * R.pi() / 3

    def verify(a, b, c, d, depth):
        t, ang = a.union(b), c.union(d)
        u = t.cosh() - t.sinh() * ang.cos()
        v = t.cosh() - t.sinh() * (period - ang).cos()
        if u < R(".815") or v > R("1.14"):
            return 1
        if u * ((1 - u) * h0).exp() + v * ((1 - v) * h0).exp() > R("3.97"):
            return 1
        assert depth < 24, (t, ang)
        m = (a + b) / 2
        n = (c + d) / 2
        return sum(
            verify(i, j, k, l, depth + 1)
            for i, j in ((a, m), (m, b))
            for k, l in ((c, n), (n, d))
        )

    print("strain-angle boxes", verify(R(".17"), R(".57"), R(0), period / 2, 0))


if __name__ == "__main__":
    penalty()
    region()
