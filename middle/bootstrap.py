"""Interval refinement of the multiplier and cost bounds for each h strip."""

from flint import arb as R, ctx

ctx.prec = 160
L = R("10.88")


def start():
    assert R("1.014") / (1 - R(".47") * R(".19")) < R("1.12")
    assert R(".47") * R("1.12") ** 2 < R(".6")
    assert (R(".011") + R("1.014") * R(".19") / 12) * R("1.12") / 12 < R(".003")
    assert R("1.14") + (R("1.52") * R(".47") + R(".80")) * R("1.12") ** 2 * R(
        ".19"
    ) < R("1.51")
    assert 96 * L * (-L).exp() / (R(6).sqrt() * (L - 1)) * R("1.51") < R(".0013")
    assert R("2.45") * R("1.014") < R("2.49")


def strip(l, r):
    # Upper bounds throughout [l,r]; h is independent of the iteration.
    b, s, y, v = map(R, (".19", "1", "1.12", ".6"))
    a = R("2.45") * (l - 1) * (-l / 2).exp()
    for it in range(25):
        tail = R("1.014") * s + v * b
        u = R(".56") / (l - 1) + tail / 12
        v = v.min(R("2.45") * u + R(".46") * y * s + R(".003")).upper()
        y = y.min(R("1.014") + v * b).upper()
        err = (R(".8") * y**2).min(
            R("2.49") * u + R(".46") * y * (tail + R(".011")) + R(".34") * y**2
        )
        s = s.min((R(".0213") + (R("1.52") * v + err) * b) / R(".86")).upper()
        assert s < 1
        loss = R(".007") * s + (R("1.12") * v + R("2.45") * (r - 1) * u**2) * b
        d = (R(".997") * (1 - s**2).sqrt() - loss).lower()
        if d > 0:
            b = b.min(a / d).upper()
    assert d > 0
    ratio = R("2.45") / d
    cost = (
        ratio * R("2.45") * (1 - 1 / r)
        + v * u * ratio**3 * (l - 1) ** 3 / l * (-l / 2).exp()
    ) / 4
    return b, s, y, v, tail, u, d, cost, d * (1 - s * s).sqrt()


def check():
    start()
    rows = [strip(L + i / R(100), L + (i + 1) / R(100)) for i in range(712)]
    out = []
    for i, name in enumerate("beta remote Y V residual U d cost projection".split()):
        values = [row[i] for row in rows]
        result = values[0]
        for val in values[1:]:
            result = result.min(val) if i in (6, 8) else result.max(val)
        print(name, result.str(9))
        out.append(result)
    for i, lim in enumerate(
        [".113", ".162", "1.045", ".26", ".194", ".073", ".935", "1.50", ".92"]
    ):
        if i in (6, 8):
            assert out[i] > R(lim)
        else:
            assert out[i] < R(lim)
    return out


if __name__ == "__main__":
    check()
