"""Certificate for deformations in a continuous range of areas."""

from center import R, ctx, data, norm, reps, multiplicity
from flint import arb_mat as M
from math import comb
from collections import defaultdict

ctx.prec = 256
D = R(".3")
L = 80
N = 22
K = 11
m = 7
end = K + 7


def radial(r, delta):
    # real W_r with even output levels, expanding the even input columns
    # of W_r W_(delta*s) by powers of its generator
    z = (-r * r / 2).exp()
    roots = [R(i).sqrt() for i in range(2 * L + 1)]
    col = [z]
    for i in range(1, 2 * L):
        col.append(col[-1] * r / roots[i])
    rows = [col[::2]]
    for n in range(1, 2 * N - 1 + K):
        col = [(roots[k] * col[k - 1] - r * v) / roots[n] for k, v in enumerate(col)]
        rows.append(col[::2])
    out = []
    for k in range(K + 1):
        out.append(rows[: 2 * N : 2])
        if k == K:
            break
        scale = delta / (k + 1)
        rows = [
            [
                scale * (roots[n + 1] * a - roots[n] * b)
                for a, b in zip(rows[n + 1], rows[n - 1])
            ]
            for n in range(len(rows) - 1)
        ]
    return out


def cosines(i, j):
    a, b = 1, 0
    out = {}
    x = norm((i, j))
    for k in range(2 * L + 1):
        if k % 6 == 0:
            out[k] = R(2 * a + b) / (2 * x ** (k // 2))
        a, b = i * a - j * b, j * a + (i + j) * b
    return out


def matrices(p):
    t0 = R(105 + 2 * p) / 40
    ww = [[R(x) / 10**16 for x in row] for row in data[p]]
    E = [v[24] for v in ww]
    H = [M(L, N) for k in range(end + 1)]
    A = [M(L, N) for k in range(end + 1)]
    B = [M(L, N) for k in range(end + 1)]
    for l, (i, j) in enumerate(reps):
        cs = cosines(i, j)
        f = R(norm((i, j))).sqrt()
        blocks = radial(t0 * f, f / 40)
        for k, arr in enumerate(blocks):
            G = M(L, N)
            X, Y = M(L, N), M(L, N)
            for n in range(N):
                for r in range(n % 3, L, 3):
                    G[r, n] = arr[n][r] * (multiplicity[l] * cs[abs(2 * (r - n))])
                if not l:
                    for r in range((n + 1) % 3, L, 3):
                        X[r, n] = arr[n][r]
                    for r in range((n - 1) % 3, L, 3):
                        Y[r, n] = arr[n][r]
            for a, w in enumerate(ww):
                H[k + a] += G * w[25 + l]
                if not l:
                    slope = -R("3.75") * w[25]
                    A[k + a] += X * slope
                    B[k + a] += Y * slope
    for i in range(N):
        H[0][i, i] += 4 * i + 1
        A[0][i + 1, i] += R((2 * i + 1) * (2 * i + 2)).sqrt()
        if i:
            B[0][i - 1, i] += R((2 * i - 1) * (2 * i)).sqrt()
    S = []
    for k, x in enumerate(H):
        diag = M(L, N)
        if k < len(E):
            for i in range(N):
                diag[i, i] = E[k]
        S.append(
            {
                (0, 0): x - diag,
                (2, 0): (x + diag) * (D**2),
                (1, 1): A[k] * 2 * D,
                (1, -1): B[k] * 2 * D,
            }
        )
    W = M(
        N,
        8,
        [ww[k][i // 3] if i % 3 == 0 else R(0) for i in range(N) for k in range(8)],
    )
    return S, E, W


def small(A):
    return M(N, A.ncols(), A.entries()[: N * A.ncols()])


def response(S0, W):
    # approximate response in Q, rational dyadic midpoints
    H = small(S0[0, 0])
    for i in range(N):
        H[i, 0] = H[0, i] = 0
    H[0, 0] = 1
    inv = H.inv()
    inv[0, 0] = 0
    X = {ij: small(v) for ij, v in S0.items() if ij != (0, 0)}
    vec = M(N, 1, [W[i, 0] for i in range(N)])
    Y = {}
    for k in range(m + 1):
        for j in range(-k - 1, k + 2, 2):
            if not k:
                z = (X[1, j] * vec) * (1 / (2 * D))
            else:
                z = M(N, 1)
                for (a, b), op in X.items():
                    if (k - a, j - b) in Y:
                        z -= op * Y[k - a, j - b]
            y = inv * z
            Y[k, j] = M(
                N,
                1,
                [
                    t.mid() if (i - j) % 3 == 0 and i else R(0)
                    for i, t in enumerate(y.entries())
                ],
            )
    return list(Y), M(N, len(Y), [col[i, 0] for i in range(N) for col in Y.values()])


def size(V, wt):
    total = R(0)
    for i in range(V.ncols()):
        total += sum(V[j, i] ** 2 * wt[j] for j in range(V.nrows())).sqrt()
    return total


def assemble(s, e, w):
    idx, Y = response(s[0], w)
    y0 = size(Y, [1] * N)
    yH = size(Y, [4 * i + 1 for i in range(N)])
    Rsum = R(0)
    energy = defaultdict(lambda: R(0))
    # dictionary keys: (degree in area coordinate, degree in d/.3, angular frequency).
    bterms = defaultdict(lambda: M(L, 1))
    for k, ops in enumerate(s):
        for j in (-1, 1):
            P = (ops[1, j] * w) * (1 / (2 * D))
            for i in range(w.ncols()):
                bterms[k + i, j] += M(L, 1, [P[r, i] for r in range(L)])
    # d E u, the zero-frequency part of T_d w / (2d)
    for k, energy_coeff in enumerate(e):
        for i in range(w.ncols()):
            bterms[k + i, 0] += M(
                L, 1, [D * energy_coeff * w[r, i] if r < N else R(0) for r in range(L)]
            )
    for k in range(len(s) + w.ncols() - 1):
        res = defaultdict(lambda: M(L, 1))
        if k < len(s):
            for (a, b), op in s[k].items():
                P = op * Y
                for i, (l, j) in enumerate(idx):
                    res[l + a, j + b] += M(L, 1, [P[r, i] for r in range(L)])
        for j in (-1, 1):
            res[0, j] -= bterms[k, j]
        res[1, 0] -= bterms[k, 0]
        for (n, p), v in res.items():
            Rsum += sum(
                abs(v[i, 0]).upper() ** 2 / (4 * i + 1)
                for i in range(1, L)
                if (i - p) % 3 == 0
            ).sqrt()
            if n == 0 or (n == 1 and not p):
                v = v - bterms[k, p]
            dot = Y.transpose() * small(v)
            for i, (l, j) in enumerate(idx):
                if (p - j) % 3 == 0:
                    energy[k, l + n, abs(p - j)] += dot[i, 0]
        if k < len(e):
            energy[k, 0, 0] += e[k] / 2
    return energy, Rsum, y0, yH


def bound(table):
    # Bernstein in d/.3 and local s; bound nonconstant angular terms by moduli.
    b = defaultdict(lambda: R(0))
    n = 2 * m + 2
    for (k, j, p), v in table.items():
        for i in range(j, n + 1):
            b[i, k, p] += v * comb(i, j) / comb(n, j)
    d = end + 7
    idx = [(j, k) for j in range(n + 1) for k in range(0, n + 1, 3)]
    B = M(d + 1, len(idx), [b[i, k, p] for k in range(d + 1) for i, p in idx])
    nf = n // 3 + 1
    low = R(1)
    for sign in [-1, 1]:
        T = M(
            d + 1,
            d + 1,
            [
                R(comb(i, j)) * sign**j / comb(d, j)
                for i in range(d + 1)
                for j in range(d + 1)
            ],
        )
        G = T * B
        for i in range(d + 1):
            for j in range(0, len(idx), nf):
                low = low.min(G[i, j] - sum(abs(G[i, j + p]) for p in range(1, nf)))
    return low


def certificate():
    for p, row in enumerate(data):
        a = [sum(R(abs(v)) / 10**16 for v in col) for col in zip(*row)]
        assert a[25] < R(".22") and R(2) * row[0][25] / 10**16 > a[25]
        assert sum(v * g for v, g in zip(a[26:], multiplicity[1:])) < R(".05")
        assert sum(a[8:24]) < R(".000015")
        assert (
            sum(v * v * (12 * i + 1) for i, v in enumerate(a[8:24], 8))
            < R(".00009") ** 2
        )
        energy, rs, y0, yH = assemble(*matrices(p))
        assert y0 < R(".56") and yH < R("1.51")
        gap = bound(energy)
        net = gap - R(".0004") - (rs + R(".0022")) ** 2 / R(".19")
        print(
            p,
            "energy",
            gap.str(7),
            "residual",
            rs.str(7),
            "net",
            net.str(7),
            flush=True,
        )
        assert net > R(".00025")


if __name__ == "__main__":
    certificate()
