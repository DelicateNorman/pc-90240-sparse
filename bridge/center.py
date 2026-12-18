"""Continuous triangular data: an enclosure independent of the floating search."""

from flint import ctx, arb as R, arb_poly as Poly
from math import factorial
from pathlib import Path
from collections import defaultdict
import json

ctx.prec = 512
data = json.loads(Path("data.json").read_text())
assert len(data) == 14 and all(len(row) == 8 for row in data)
assert all(len(v) == 33 and all(type(i) == int for i in v) for row in data for v in row)
reps = ((1, 0), (1, 1), (2, 0), (2, 1), (3, 0), (2, 2), (3, 1), (4, 0))
fac = [factorial(i) for i in range(139)]
roots = [R(f).sqrt() for f in fac]
expoly = Poly([1 / R(f) for f in fac])


def norm(p):
    i, j = p
    return i * i + i * j + j * j


def orbit(i, j):
    pts = set()
    for a, b in [(i, j), (i + j, -j)]:
        for _ in range(6):
            pts.add((a, b))
            a, b = -b, a + b
    return pts


def angles(i, j):
    # Real part of (i+omega*j)^(6d), multiplied by 2 for d>0.
    a, b = 1, 0
    vals = [1]
    for k in range(138):
        a, b = i * a - j * b, j * a + (i + j) * b
        if k % 6 == 5:
            vals.append(2 * a + b)
    return vals


def lattice():
    table = {}
    for l in range(14):
        for j in range(l // 2 + 1):
            p = (l - j, j)
            for v in orbit(*p):
                assert v not in table
                table[v] = p
    assert len(table) == 547
    return table


index = lattice()
orbits = {p: (len(orbit(*p)), angles(*p)) for p in sorted(set(index.values()))}
multiplicity = [orbits[p][0] for p in reps]


def convolution():
    by = {p: n for n, m in enumerate(reps) for p in orbit(*m)}
    coeff = defaultdict(int)
    for (a, b), r in by.items():
        for (i, j), s in by.items():
            coeff[index[a + i, b + j], min(r, s), max(r, s), abs(a * j - b * i)] += 1
    return coeff


square = convolution()


def evaluate(coeff, s):
    out = [R(0)] * 33
    for row in coeff[::-1]:
        out = [a * s + b for a, b in zip(out, row)]
    return [v / 10**16 for v in out]


def matrices(w):
    # Autocorrelation and its symmetrization with one factor H.
    amp = [roots[6 * i] * a for i, a in enumerate(w)]
    out = []
    for k in range(24):
        d = 6 * k
        n = 138 - d
        a = [R(0)] * (n + 1)
        b = [R(0)] * (n + 1)
        for i in range(24 - k):
            v = amp[i] * amp[i + k]
            a[n - 6 * i] = v
            b[n - 6 * i] = (12 * i + d + 1) * v
        for row in (a, b):
            z = Poly(row) * expoly
            out.append(
                Poly([z[n - i] * (-1) ** i / fac[i] / fac[d + i] for i in range(n + 1)])
            )
    return out


def point(t, row):
    w = row[:24]
    E = row[24]
    p = row[25:]
    h = t * t
    polys = matrices(w)
    sums = {}
    h3 = [h ** (3 * k) for k in range(24)]
    for m in set(map(norm, orbits)):
        x = m * h
        e = (-x / 2).exp()
        sums[m] = [
            [poly(x) * h3[k] * e for k, poly in enumerate(polys[r::2])] for r in (0, 1)
        ]
    F = {}
    D = R(0)
    for v, (nn, a) in orbits.items():
        m = norm(v)
        z = sum(u * q for u, q in zip(sums[m][0], a))
        F[v] = z
        D += nn * ((1 + 2 * h * m) * (z - int(not m))) ** 2
    var = sum(((12 * i + 1 - E) * u) ** 2 for i, u in enumerate(w))
    for v, c in zip(reps, p):
        n, a = orbits[v]
        var += 2 * c * (sum(u * q for u, q in zip(sums[norm(v)][1], a)) - E * F[v]) * n
    phi = h * R(3).sqrt() / 2
    cos = [(i * phi).cos() for i in range(17)]
    var += sum(n * p[r] * p[s] * cos[k] * F[v] for (v, r, s, k), n in square.items())
    return var.sqrt(), D.sqrt()


def nodes(order=36):
    ss = [((2 * i + 1) * R.pi() / (2 * order)).cos() for i in range(order)]
    for i, coeff in enumerate(data):
        a = b = R(0)
        for s in ss:
            v, g = point((105 + 2 * i + s) / 40, evaluate(coeff, s))
            a = a.max(v.upper())
            b = b.max(g.upper())
        print(i, "nodes", a.str(7), b.str(7), flush=True)
        assert a < R("3.8e-7") and b < R("4.4e-7")


def geometry():
    # Precision independent of center generator. B_n^2 are coherent moments.
    def B(n):
        return R(9 + 6 * (n + 1) + (n + 1) * (n + 2)) / 3

    err = R(0)
    for coeff in data:
        a = [R(sum(abs(x) for x in col)) / 10**16 for col in zip(*coeff)]
        assert sum(a[:24]) < R("1.1")
        assert 2 * R(coeff[0][0]) / 10**16 - a[0] > R(".999")
        assert a[24] < R("1.023")
        assert sum(x * m for x, m in zip(a[25:], multiplicity)) < R("1.35")
        nrows = list(zip(range(0, 144, 6), a))
        assert (
            R("1.25") * sum((2 * n + 1) ** 2 * v**2 * B(n) for n, v in nrows)
            < R("5.1") ** 2
        )
        assert (
            R("1.25")
            * sum((n * B(n - 1) + (n + 1) * B(n + 1)) * v**2 for n, v in nrows)
            < R("3.6") ** 2
        )
        w = [Poly([R(x) / 10**16 for x in row]) for row in list(zip(*coeff))[:24]]
        err = err.max(sum(abs(c) for c in (sum(z * z for z in w) - 1).coeffs()))
    assert err < R("1e-9")
    print("data bounds OK, normalization error", err.str(6))


def lebesgue(n=36):
    a = R.pi() / n
    grid = [(a * (R(i) + R(".5"))) for i in range(n)]
    xx = [(s.cos(), s.sin()) for s in grid]
    D = R(2 * sum(i * i for i in range(n))).sqrt()
    m = 1024
    y = R(0)
    for r in range(m):
        theta = R.pi() * (R(r) + R(".5")) / m
        z = theta.cos()
        val = abs((n * theta).cos()) * sum(abs(w / (z - x)) for x, w in xx) / n
        y = y.max(val)
    bound = y + D * R.pi() / (2 * m)
    print("Lebesgue", bound.str(6))
    assert bound < 4


def between(n=36):
    # Majorize ordinary Taylor coefficients in a local shift of s.
    W = Poly([0, 1]) + 1
    error1 = error2 = R(0)

    def shift(m):
        q = R(2) * R(138 + n).sqrt() * m / 40
        return Poly([q**k / factorial(k) for k in range(n + 1)])

    short = shift(4)
    large = shift(13)
    D = 1 + 2 * 13**2 * ((105 + 2 * 13 + W) * R(".025")) ** 2
    for coeff in data:
        U = sum(
            sum(R(abs(x)) / 10**16 for x in row[:24]) * W**i
            for i, row in enumerate(coeff)
        )
        V = sum(
            sum(R(abs(x)) * m / 10**16 for x, m in zip(row[25:], multiplicity)) * W**i
            for i, row in enumerate(coeff)
        )
        error1 = error1.max((short * U * V)[n] * R(2) ** (1 - n))
        error2 = error2.max((large * D * U * U)[n] * R(547).sqrt() * R(2) ** (1 - n))
    print("interpolation errors", error1.str(6), error2.str(6))
    assert error1 < R("1e-9") and error2 < R("1e-9")

    L = 14
    a = R(".75") * R("2.6") ** 2
    x = a * L * L
    p = 138
    tail = (
        2
        * 6
        * L
        * R("1.1") ** 2
        * (1 + 2 * R("3.3") ** 2 * L**2)
        * x**p
        / fac[p]
        * (-x / 2 + p * p / x).exp()
    )
    ratio = ((2 * p + 3) / R(L) - a * (2 * L + 1) / 2).exp()
    print("weighted tail", tail.str(6))
    assert x > 2 * p and ratio < R(".5") and tail < R("1e-15")


if __name__ == "__main__":
    geometry()
    lebesgue()
    between()
    nodes()
