"""Rational bounds in the sparse rank-one argument. Do not disable asserts."""

from fractions import Fraction as Q
from math import factorial


def expminus(t, terms):
    # Positive series for exp(t). Invert to enclose exp(-t).
    series = sum(t**j / factorial(j) for j in range(terms + 1))
    ratio = t / (terms + 2)
    assert 0 < ratio < 1
    upper = series + t ** (terms + 1) / factorial(terms + 1) / (1 - ratio)
    return 1 / upper, 1 / series


def shells(h):
    one = expminus(h / 2, 35)[1]
    tail = 48 * h * expminus(3 * h / 2, 70)[1]
    ratio = Q(27, 8) * expminus(15 * h / 8, 70)[1]
    assert ratio < Q(1, 2)
    w = 6 * (h - 1) * one + 2 * tail
    print("weighted Gaussian", float(w), "tail bound", float(2 * tail))
    assert w < Q(".26")
    assert w / (h - 1) < Q(".0265")
    assert one * w / (h - 1) < Q(".011") ** 2
    assert (h - 1) * one * w < Q(".106") ** 2
    schur = Q(1, 16) + 6 / (4 + h) ** 2 + Q(6, 4) / (3 * h / 4) ** 2
    print("cell square sum", float(schur))
    assert schur < Q(".34") ** 2


def linear():
    a, l, f, s = map(Q, ("1.014", "1.123", ".011", ".0265"))
    assert a**2 > 1 + s and l**2 > 1 + Q(".26")
    assert 1 - s - f**2 > Q(".986") ** 2
    assert Q(7, 36) * l**2 < Q(".5") ** 2
    assert Q(1, 6**2 * 7) < Q(".064") ** 2
    defect = 2 * s + f**2 + l * (Q(".064") * a + f)
    print("Schur defect", float(defect))
    assert defect < Q(".14")
    assert a / Q(".86") < Q("1.2")
    assert Q(".5") / Q(".986") < Q(".51")
    assert Q("1.2") ** 2 * Q(".986") ** 2 * (1 - Q(".51") ** 2) > 1
    assert a**2 * Q(29, 144) < Q(".46") ** 2


def nonlinear(r):
    mu = Q(".011") + Q("1.014") * r / 12
    assert Q(".46") + mu / 12 < Q(".47")
    assert 2 * Q(".46") + (2 * Q(".011") + 3 * Q("1.014") * r / 12) / 12 < Q(".94")
    value = Q("1.2") * (Q(".106") + Q("1.27") * r**2)
    lip = Q("1.2") * Q("2.54") * r
    print("image, Lipschitz", float(value), float(lip))
    assert value < r and lip < Q(".58")
    assert mu * r < Q(".006")
    assert 2 - 6 * Q(".34") * r - Q(".006") > Q("1.6")


if __name__ == "__main__":
    shells(Q("10.88"))
    linear()
    nonlinear(Q(".19"))
