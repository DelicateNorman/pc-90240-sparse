"""Uniform first-orbit and linear strain estimates, 10.88 <= h <= 18."""

from flint import arb as R, ctx
from math import factorial

ctx.prec = 160
lo = R("10.88")
eps = R("1e-20")
fac = [factorial(n) for n in range(182)]


def tails():
    # Series for d, inverse moment, and squared response, n >= 120.
    assert 2 * 6 * R(18) ** 120 * 120**4 / fac[120] < eps
    assert R(18) / 121 * (R(121) / 120) ** 4 < R(".5")
    # The kernel series at orbits of norm 3 and 4, n >= 180.
    assert 2 * 200 * R(36) ** 180 / fac[180] < eps
    # Shell l >= 3 in the first column, via the absolute exponential series.
    a = R(".75").sqrt()
    lead = R(18).sqrt() * 9 * lo / R(6).sqrt() * (-lo * (3 * a - 1) ** 2 / 2).exp()
    ratio = (R(4) / 3) ** 3 * (-lo * (7 * a * a - 2 * a) / 2).exp()
    assert ratio < R(".01") and lead / R(".99") < R(".0002")


def moment(h):
    # Poisson weights WITHOUT the angular filter.
    y = 6 * (-h).exp()
    d, v, response = R(0), R(0), R(0)
    for n in range(1, 120):
        y *= h / n
        if n % 6 == 0:
            d += y / n
            v += y / n**2
            response += y * (n - 1) / (4 * n * (2 * n - 3))
        if n % 6 == 2:
            t = ((n - h) ** 2 - n) / (4 * h)
            if n > 2:
                t += n * (n - 1) / (2 * (n - 2) * h)
            response += y * t**2 / (2 * n + 1)
    return (h - 1) * d, (h - 1) ** 2 * v, response


def column(x, m):
    t = (x * R(m).sqrt()) ** 6
    if m == 3:
        t = -t
    s = R(0)
    for n in range(174, 0, -6):
        s = (s + R(1) / (fac[n] * n)) * t
    return R(6).sqrt() * (m * x - 1) * (-(m + 1) * x / 2).exp() * s


def certify():
    tails()
    small, large, vv, rr, kk = R(9), R(0), R(0), R(0), R(0)
    assert 8 * R(6).sqrt() * (-lo / 2).exp() < R(".09")
    step = R(".002")
    for i in range(3560):
        x = lo + i * step
        h = x.union(x + step)
        d, v, r = moment(h)
        small = small.min(d.lower())
        large = large.max(d.upper())
        vv = vv.max(v.upper())
        rr = rr.max(r.upper())
        # |F_m'| <= 2.5 |F_m| + .09 on each cell.
        col = [
            (abs(column(x + step / 2, m)) + eps + R(".00009")) / R(".9975")
            for m in (3, 4)
        ]
        kk = kk.max((6 * sum(y * y for y in col)).upper())
    print("d between", small.str(8), large.str(8))
    print(
        "moment, strain, remote column",
        (vv + eps).sqrt().str(8),
        (rr + eps).sqrt().str(8),
        (kk.sqrt() + R(".0002")).str(8),
    )
    assert small - eps > R(".997") and large + eps < R("1.02")
    assert vv + eps < R("1.12") ** 2
    assert rr + eps < R(".185") ** 2
    assert kk.sqrt() + R(".0002") < R(".02")
    print("3560 h intervals passed")


if __name__ == "__main__":
    certify()
