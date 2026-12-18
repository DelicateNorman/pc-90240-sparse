"""Additional sample checks. All primary enclosures are in center, shape and margins."""

import numpy as np
from scipy.special import gammaln, eval_genlaguerre
from math import comb
from center import R, data, evaluate, point, ctx
from shape import matrices, assemble, response, N


def radial(h, length, n, k):
    # No three-term recurrence. Here n,k are actual even output/input levels.
    x = h * length
    i = n[:, None]
    d = abs(i - k)
    small = np.minimum(i, k)
    large = small + d
    return np.exp(
        (gammaln(small + 1) - gammaln(large + 1) + d * np.log(x) - x) / 2
    ) * eval_genlaguerre(small, d, x)


def points():
    for a in range(-5, 6):
        for b in range(-5, 6):
            m = a * a + a * b + b * b
            if m and m <= 16:
                yield m, np.angle(a + b * np.exp(1j * np.pi / 3))


def direct(h, n, k, c, angle):
    # Assemble each rotated shift separately in the even number basis.
    pot = 0j
    slope = 0j
    for j, m in enumerate((1, 3, 4, 7, 9, 12, 13, 16)):
        r = radial(h, m, n, k)
        for m0, q in points():
            if m0 != m:
                continue
            W = np.exp(1j * q * (n[:, None] - k)) * r
            pot += c[j] * W
            if m == 1:
                slope -= 1.25 * c[0] * np.cos(angle - 2 * q) * W
    for i, u in enumerate(k):
        pot[n == u, i] += 2 * u + 1
        if u >= 2:
            slope[n == u - 2, i] += np.exp(-1j * angle) * np.sqrt(u * (u - 1))
        slope[n == u + 2, i] += np.exp(1j * angle) * np.sqrt((u + 1) * (u + 2))
    return pot, slope


def probe(i, x):
    t = (105 + 2 * i + R(x)) / 40
    row = evaluate(data[i], R(x))
    h = float(t * t)
    w = np.array(list(map(float, row[:24])))
    E = float(row[24])
    c = list(map(float, row[25:]))
    n = np.arange(0, 865, 6)
    k = n[:24]
    A, _ = direct(h, n, k, c, 0)
    r = A @ w
    r[:24] -= E * w
    d = abs(w @ w - 1) ** 2
    # Full shells by brute force using direct Laguerre, no polynomial contraction.
    cached = {}
    for a in range(-13, 14):
        for b in range(-13, 14):
            m = a * a + a * b + b * b
            if not m or abs(a + b) > 13:
                continue
            ang = np.angle(a + b * np.exp(1j * np.pi / 3))
            if m not in cached:
                cached[m] = radial(h, m, k, k)
            v = w * np.exp(1j * ang * k)
            d += abs(np.vdot(v, cached[m] @ v) * (1 + 2 * m * h)) ** 2
    ctx.prec = 576
    ar, br = point(t, row)
    assert abs(np.linalg.norm(r) - float(ar)) < 2e-11
    assert abs(np.sqrt(d) - float(br)) < 2e-11
    ctx.prec = 256
    return np.linalg.norm(r), np.sqrt(d)


def check_response(i):
    args = matrices(i)
    en, rs, _, _ = assemble(*args)
    idx, Y = response(args[0][0], args[2])
    Y = np.array([float(x) for x in Y.entries()]).reshape(N, len(idx))
    for s, p, phi in [
        (-1.0, 1.0, 0.0),
        (0.0625, 0.7, 1.03),
        (1.0, 1.0, np.pi / 3),
        (-0.5, 0.0, np.pi * 0.7),
    ]:
        t = (105 + 2 * i + s) / 40
        h = t * t
        row = [float(x) for x in evaluate(data[i], R(s))]
        target = row[24]
        phi_w = np.zeros(120)
        phi_w[:72:3] = row[:24]
        lev = np.arange(120) * 2
        A, B = direct(h, lev, lev, row[25:], phi)
        y = np.zeros_like(phi_w, dtype=complex)
        y[:N] = Y @ np.array([p**d * np.exp(1j * j * phi) for d, j in idx])
        d = 0.3 * p
        T = (1 + d * d) * A + 2 * d * B - (1 - d * d) * target * np.eye(len(lev))
        source = B @ phi_w + d * target * phi_w
        val = target / 2 + (np.vdot(y, T @ y - 2 * source)).real
        err = (T @ y - source)[1:] / np.sqrt(1 + 2 * lev[1:])
        ref = sum(
            float(v) * s**k * p**m * np.cos(phi * j) for (k, m, j), v in en.items()
        )
        assert abs(val - ref) < 3e-5, (val, ref)
        assert np.linalg.norm(err) < float(rs) + 0.002, (np.linalg.norm(err), rs)
        # Recover the same scalar by expanding the full deformed Rayleigh
        # numerator without using the truncated polynomial calculation.
        if p:
            Spsi = A @ phi_w - target * phi_w
            z = phi_w - 2 * d * y
            defect = (np.vdot(phi_w, Spsi).real - 4 * d * np.vdot(y, Spsi).real) * (
                1 + d * d
            )
            expanded = (np.vdot(z, T @ z).real - defect) / (4 * d * d) + target * (
                1 - np.vdot(phi_w, phi_w).real
            ) / 2
            assert abs(expanded - val) < 1e-11
            if s == -1.0 and i == 0:
                wrong = target / 2 + np.vdot(y, T @ y - 2 * B @ phi_w).real
                assert abs(expanded - wrong) > 1e-4
                print(
                    "missing quadratic source rejected, discrepancy",
                    abs(expanded - wrong),
                )
        spec = np.linalg.eigvalsh(T)[0]
        assert spec > -1e-9 and (not p or spec > 0.00025 * d * d)
    print("strip", i, "four response tests OK", flush=True)


if __name__ == "__main__":
    stats = [probe(i, x) for i in range(14) for x in (-1, 0.125, 1)]
    print("42 center comparisons; sample maxima", np.max(stats, axis=0), flush=True)
    for i in (0, 2, 6, 10, 13):
        check_response(i)
