"""Numerical scouting only."""

import numpy as np
from scipy.special import eval_genlaguerre as lag, gammaln
from scipy.optimize import root


def indices(M):
    return sorted(
        (
            (i, j)
            for i in range(1, M + 1)
            for j in range(i + 1)
            if i * i + i * j + j * j <= M
        ),
        key=lambda p: p[0] ** 2 + p[0] * p[1] + p[1] ** 2,
    )


def mult(i, j):
    return 6 if not j or i == j else 12


def mat(h, n, m, d=0, step=2):
    i, j = m
    a = np.arange(n) * step
    y = np.minimum(a[:, None], a)
    z = a[:, None] - a
    u = abs(z)
    shift = z - 2 * d
    theta = np.angle(i + j * np.exp(np.pi * 1j / 3))
    x = h * (i * i + i * j + j * j)
    c = mult(i, j) * np.cos(shift * theta) * (shift % 6 == 0)
    return (
        c
        * np.exp((gammaln(y + 1) - gammaln(y + u + 1) + u * np.log(x) - x) * 0.5)
        * lag(y, u, x)
    )


def center(h, M=16, k=26):
    ms = np.array([mat(h, k, p, step=6) for p in indices(M)])

    def fun(c, full=False):
        H = np.diag(12 * np.arange(k) + 1) + np.einsum("k,kij->ij", c, ms)
        v, V = np.linalg.eigh(H)
        w = V[:, 0] * np.sign(V[0, 0])
        A = ms @ w
        B = (A @ V[:, 1:]) / np.sqrt(v[1:] - v[0])
        if full:
            return w, v[0], H
        return A @ w, -2 * B @ B.T

    x = np.zeros(len(ms))
    x[0] = (h - 1) * np.exp(-h / 2)
    sol = root(fun, x, jac=True, tol=1e-11)
    return *fun(sol.x, True), sol.x


def build():
    import json

    x = np.cos(np.pi * (np.arange(8) + 0.5) / 8)
    rows = []
    for i in range(14):
        dat = []
        for t in 2.625 + 0.05 * i + 0.025 * x:
            w, e, H, c = center(t * t, 16, 24)
            dat.append(np.r_[w, e, c])
        z = np.polynomial.chebyshev.chebfit(x, np.array(dat), 7)
        p = np.array(
            [
                np.pad(v, (0, 8 - len(v)))
                for v in map(np.polynomial.chebyshev.cheb2poly, z.T)
            ]
        ).T
        rows.append([[int(round(r * 10**16)) for r in row] for row in p])
    with open("generated.json", "w") as f:
        json.dump(rows, f, indent=1)


if __name__ == "__main__":
    build()
