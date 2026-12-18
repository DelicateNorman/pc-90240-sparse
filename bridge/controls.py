"""Reject wrong energy, nearest multiplier, and an angular-certificate change."""

import center as c
from shape import matrices, bound
from flint import ctx, arb as R


def tests():
    ctx.prec = 512
    for i in (0, 13):
        t = R(105 + 2 * i) / 40
        a = c.evaluate(c.data[i], R(0))
        for col in (24, 25):
            for sign in (-1, 1):
                row = a.copy()
                row[col] += R(sign) / 10000
                residual, _ = c.point(t, row)
                assert residual > R("3.8e-7")
    # Keep only the response of order zero at the worst-area end.
    # It should fail the full residual budget.
    import shape

    ctx.prec = 256
    shape.m = 0
    en, err, _, _ = shape.assemble(*matrices(13))
    assert bound(en) - R(".0004") - (err + R(".0022")) ** 2 / R(".19") < 0
    print("8 data changes and the degree-zero response rejected")


if __name__ == "__main__":
    tests()
