"""Exact polynomial lower bound for the angular minimum on [0, 2.2]."""

from fractions import Fraction as Q
from math import factorial as fac, comb


def margin(gain, endpoint):
    # Lower expansions of (2 exp(s/2) + exp(-s))/3.
    p = [Q(0)] * 19
    for k in range(12):
        p[k] = (2 * Q(1, 2**k) + (-1)**k) / (3 * fac(k))
    # Upper expansion of (1 + gain*s^2) exp(s^2/18).
    for j in range(9):
        a = Q(1, 18**j * fac(j))
        if j == 8:
            a /= 1 - endpoint**2 / (18 * 9)
        p[2*j] -= a
        p[2*j+2] -= a * gain
    assert p[0] == p[1] == 0
    n = 16
    return [
        sum(p[j+2] * endpoint**j * Q(comb(i, j), comb(n, j))
            for j in range(i + 1))
        for i in range(n + 1)
    ]


if __name__ == "__main__":
    bound = margin(Q(".11"), Q("2.2"))
    print(len(bound), "Bernstein coefficients; minimum", float(min(bound)))
    assert min(bound) > Q(".003")
    assert margin(Q(".12"), Q("2.2"))[-1] < 0
    print("larger gain rejected")
