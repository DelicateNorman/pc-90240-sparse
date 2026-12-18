"""Scalar estimates for the 2.6 <= sqrt(h) <= 3.3 bridge."""

from flint import arb as R, ctx
from center import data
from math import factorial

ctx.prec = 192
h = R("6.76")
D = R(".30")
rho = R(".00005")


def inverse():
    # Coherent synthesis, form bound, inversion
    assert (1 + 6 * (-h / 2).exp() + 24 * (-3 * h / 2).exp()) < R("1.25")
    assert 2 * (-15 * h / 8).exp() < R(".5")
    assert R(1) / 16 + 6 / (4 + h) ** 2 + R("1.5") / (R(".75") * h) ** 2 < R(".42") ** 2
    assert R("1.25") * 17 / 3 < R("2.7") ** 2
    assert 2 * R("2.7") + R(".42") * 17 < 14
    assert 1 + R(6) / 100 * R("1.25") < 4
    assert R(1) + 2 * h > 14
    assert 1 / (1 - R(".000004")) < R("1.01")
    assert 1 + R("1e-9") < R(".28") * R(".999") * R(13).sqrt()
    assert 1 < R(".072") * R(".999") * 14
    a = R("1.5")
    l = R(".28") * a + R(".072")
    b = R("1.01") * (R("1.01") + (R("5.1") + R("1.01") * R("2.4")) * l + R("7.2") * a)
    assert R("2.4") * l * l + l + b / 14 < a * a
    assert b < 19 and 1 + R("2.4") * l + R("1.01") * b < 19
    defect = (
        4 * R("3.8e-7")
        + R("1e-9")
        + (4 * R("4.4e-7") + R("1e-9") + R("1e-15") + 14 * R("1e-9")) / 2
    )
    assert defect < R("2.5e-6")
    assert 19 * (R("2.5e-6") + 17 * rho**2) < rho
    assert 19 * 34 * rho < R(".036")
    print("inverse bound 19, data", defect.str(8), "Lipschitz", (19 * 34 * rho).str(8))


def tall():
    r = 2 * D / (1 + D**2)
    assert r > R(".55")
    u = R(".661")
    assert R(2) / 3 * (u + R(".75") / u) < (1 + D**2) / (1 - D**2)
    assert R(2) / 3 * R("1.75") < (1 + D**2) / (1 - D**2)
    assert R("2.5") * (-u * h / 2).exp() + R("1.25") * (-u * h).exp() < R(".3")
    gap = R(1)
    for i, p in enumerate(data):
        hmax = (R(106 + 2 * i) / 40) ** 2
        E = sum(R(abs(row[24])) for row in p) / 10**16
        gap = gap.min(R("1.25") * (-u * hmax).exp() - (E + rho - 1) / 2)
    assert gap > R(".0005")
    print("outer gap", gap.str(8))


def shapes():
    scale = 1 + D**2
    corr = scale * R(".42") * R(7) / 5 + 2 * D**2 / 5
    assert corr < R(".7")
    loss = scale * R("1.35") + R("1.023")
    high = (1 - D) ** 2 * (1 - loss / ((1 - D**2) * (1 + 4 * (1 - D**2).sqrt())))
    assert high - corr * rho > R(".20")
    odd_relative = (2 * scale * R(".42") + 2 * D**2) * rho / (1 - D) ** 2
    assert 3 * (1 - D**2) * (1 - odd_relative) - loss > R(".20")
    assert 1 - 2 * D * R("1.25") / scale > 0
    assert 5 * R(".22") < R("1.10001")
    # Common Taylor error for all projected displacements at input levels <=42
    rem = (2 * R(54).sqrt() / 10) ** 12 / factorial(12)
    assert rem < R("2.2e-7")
    assert (scale * R("1.35") + 2 * D * R("1.1")) * rem < R("5e-7")
    assert R("1.1") * R("1.1") * rem < R("3e-7")
    # Energy, and residual tested on the even vacuum complement
    H = R("1.51")
    y = R(".56")
    z = R(".000015")
    eps = R("1.1")
    energy = (
        (R(".5") + R(".7") * H**2 + 2 * (H + eps * y)) * rho
        + 2 * y * eps * z
        + R("5e-7") * y * y
        + 2 * y * R("3e-7")
    )
    source = D * (R("2.023") * rho + R("1.023") * z)
    energy += 2 * y * source
    tail = (43 * ((11 + 2 * (R(42) * 11 / 2).sqrt()) - 118 * R(2).log()).exp()).sqrt()
    assert tail < R("2e-8")
    res = (
        (R(".7") * H + 1 + eps / R(5).sqrt()) * rho
        + R(".00009")
        + eps * z / R(5).sqrt()
    )
    res += source
    res += R("5e-7") * y + R("3e-7")
    res += (
        y * scale * R(".05")
        + tail * ((scale * R("1.35") + 2 * D * eps) * y + eps * R("1.1"))
    ) / R(321).sqrt()
    print("energy and dual norm errors", energy.str(9), res.str(9))
    assert energy < R(".0004") and res < R(".0022")
    assert R(".001") > 2 * R(".00025") * (1 + 2 * D * y) ** 2
    assert R(".01") > 2 * R(".00025") * D**2
    assert 2 / (1 - D**2) < R("2.20")
    assert R(".000125") / R("2.20") ** 2 > R(".0004") * h**2 * (-h).exp()
    assert R(".0005") > R(".0004") * h * (-h).exp()


if __name__ == "__main__":
    inverse()
    tall()
    shapes()
