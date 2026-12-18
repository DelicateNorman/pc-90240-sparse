"""Independent rational checks, with strain expressed through a reduced basis."""

from math import factorial as fac, comb
from fractions import Fraction as Q


def exp_low(x, n):
    assert n % 2 == 1
    y = Q(1)
    for i in range(n, 0, -1):
        y = 1 + y * x / i
    return y


def G(lo, hi):
    s = sum(hi**i / (fac(i) * (i - Q(".3"))) for i in range(2, 60, 2))
    return (s + 2 * hi**60 / fac(60)) / exp_low(lo, 39)


def diagonal():
    bound = max(G(Q(k, 100), Q(k + 1, 100)) for k in range(300))
    assert bound < Q(".2")
    assert Q(".2") * (3 - Q(".3")) > Q(".5")
    a = Q("8.88")
    assert G(a, a) < (1 - Q(".411") * a / (a - 1)) / (a - 1)
    # x F' + (x-.3)F - 1/2, times 10000*(x-1)^3, around x=a.
    assert 890 * a**3 - 8547 * a**2 + 13877 * a + 2000 > 0
    assert 2670 * a**2 - 17094 * a + 13877 > 0
    assert 2670 * a - 8547 > 0
    print("ODE barriers for G OK; over [0,3]", float(bound))


def strain(a=Q(".815"), b=Q(".93"), c=Q(0), d=Q(".5"), depth=0):
    assert depth < 24
    # p in [a,b], mate projection in [c,d].
    v = b * d**2 + Q(".75") / a
    if v < a:
        return 1
    if Q(2, 3) * (b * (1 + c * c - c) + Q(".75") / a) < 1 + Q(".17") ** 2 / 2:
        return 1
    cost = sum(t * exp_low((1 - t) * Q("10.88"), 11) for t in (b, v))
    if cost > Q("3.97"):
        return 1
    x, y = (a + b) / 2, (c + d) / 2
    return sum(
        strain(i, j, k, l, depth + 1)
        for i, j in ((a, x), (x, b))
        for k, l in ((c, y), (y, d))
    )


def polynomial(l, r, linear, gain):
    # Lower Taylor polynomials on the left. Geometric remainder on the right.
    p = [Q(0)] * 19
    for j in range(12):
        p[j] = (2 * Q(1, 2**j) + (-1) ** j) / (3 * fac(j))
    m, scale = (1, Q(".085")) if linear else (2, 1 / Q("10.88"))
    for j in range(9):
        t = scale**j / fac(j)
        if j == 8:
            t /= 1 - scale * r**m / 9
        p[j * m] -= t
        p[j * m + 2] -= t * gain
    if not linear:
        assert p[0] == p[1] == 0
        p = p[2:]
    n = len(p) - 1
    q = [
        sum(p[j] * comb(j, i) * l ** (j - i) * (r - l) ** i for j in range(i, n + 1))
        for i in range(n + 1)
    ]
    return [
        sum(q[i] * Q(comb(j, i), comb(n, i)) for i in range(j + 1))
        for j in range(n + 1)
    ]


def angles():
    lo = polynomial(Q(0), Q(".94"), False, Q(".11"))
    hi = polynomial(Q(".94"), Q("1.54"), True, Q(".11"))
    assert min(lo + hi) > 0
    assert polynomial(Q(0), Q(".94"), False, Q(".13"))[-1] < 0
    print("angular polynomial lower coefficients", float(min(lo)), float(min(hi)))


def refine(l, r):
    from math import ceil

    def up(x):
        return Q(ceil(10**8 * x), 10**8)

    b, s, y, v = map(Q, (".19", "1", "1.12", ".6"))
    q = 1 / exp_low(l / 2, 39)
    for _ in range(24):
        z = Q("1.014") * s + v * b
        u = Q(".56") / (l - 1) + z / 12
        v = up(min(v, Q("2.45") * u + Q(".46") * y * s + Q(".003")))
        y = up(min(y, Q("1.014") + v * b))
        e = min(
            Q(".8") * y * y,
            Q("2.49") * u + Q(".46") * y * (z + Q(".011")) + Q(".34") * y * y,
        )
        s = up(min(s, (Q(".0213") + (Q("1.52") * v + e) * b) / Q(".86")))
        j = 1 - s * s * (1 if s > Q(".35") else Q(".52"))
        assert 0 <= j and j**2 <= 1 - s * s
        d = (
            Q(".997") * j
            - Q(".007") * s
            - (Q("1.12") * v + Q("2.45") * (r - 1) * u * u) * b
        )
        if d > 0:
            b = up(min(b, Q("2.45") * (l - 1) * q / d))
    cost = (
        Q("2.45") ** 2 * (1 - 1 / r) / d
        + v * u * (Q("2.45") / d) ** 3 * (l - 1) ** 3 / l * q
    ) / 4
    assert b < Q(".113") and s < Q(".162") and y < Q("1.045") and v < Q(".26")
    assert z < Q(".194") and u < Q(".073") and d > Q(".935")
    assert j * d > Q(".92") and cost < Q("1.50")
    return cost


if __name__ == "__main__":
    diagonal()
    angles()
    print("reduced-basis rectangles", strain())
    edges = list(map(Q, ["10.88", 11, 12, 13, 14, 16, 18]))
    print(
        "six-strip upper cost coefficient",
        float(max(refine(l, r) for l, r in zip(edges, edges[1:]))),
    )
