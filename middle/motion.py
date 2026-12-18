"""Deformed tail, Hermite windows and form constants."""

from flint import arb as R, ctx

ctx.prec = 160
h, t = R("10.88"), R(".17")


def windows():
    assert (-t).exp() > R(".84")
    assert R(".84") * h > R("9.12")
    y = R(".63") * h * 4
    assert y > R("27.4")
    # Geometric majorants for all entries with squared indices >= 3.
    assert (R("1.5") ** 9 * (-R(".63") * h * 5 / 2).exp()) < R(".001")
    tail = 12 * y**2 * (-y / 2).exp() / R(".999")
    assert tail < R(".11") * R(6).sqrt() * (h - 1) * (-h / 2).exp()
    assert R(".11") * R(".162") * R("1.51") / 2 < R(".015")
    assert 1 + 6 * (-R("9.12") / 2).exp() + tail / y**2 < R("1.04") ** 2
    assert 1 + 6 * R(".17") + tail / 2 < R("1.5") ** 2
    hi = R(0)
    for i in range(9120, 27400):
        x = R(i).union(R(i + 1)) / 1000
        poly = 1 + x * (-4 + x * (3 + x * (-R(2) / 3 + x / 24)))
        hi = hi.max((abs(poly) * (-x / 2).exp()).upper())
    assert hi < R(".30")
    assert y**4 / 24 * (-y / 2).exp() < R(".30")
    assert 1 + 6 * R(".30") + tail * y**2 / 24 < R("1.80") ** 2
    # At t=0, use monotonicity from h=10.88 for L2.
    assert (1 - 2 * h + h * h / 2) * (-h / 2).exp() < R(".17")
    print("fourth window maximum", hi.str(8), "second derivative tail", tail.str(8))


def gap():
    assert 9 * t.sinh() < R("1.54")
    assert R(".11") * R(".92") * h * h / (4 * (h - 1)) > R(".303")
    assert R(".011") + R("1.014") * R(".073") * R(".113") < R(".020")
    assert R(".073") * R("1.014") < R(".075")
    assert R(".075") / 8 + R(".262") * R(".53") * t / 3 < R(".018")
    assert R(13).sqrt() / 12 * R("1.045") < R(".315")
    assert R(30) / 9 / 144 + R(56) / 17 / 144 < R(".22") ** 2
    assert (t.exp() - 1 - t) * R(".315") / t < R(".029")
    assert R(".26") + R(".02") * R(".073") < R(".262")
    assert R(24).sqrt() / 16 < R(".307") and R(7).sqrt() / 8 < R(".331")
    err = (
        R(".185")
        + R(".22") * R(".194")
        + R(".029")
        + (R(".162") * R("1.5") + R(".02")) / R(40).sqrt()
        + t
        / 2
        / R(5).sqrt()
        * (R("1.04") / 8 + R(".307") * R("1.8") + R(".02") * R(".331"))
    )
    assert err < R(".33")
    assert R(".84") - R(".2") - R(".34") * R(".113") * 7 / 5 - R(".02") * R(
        ".113"
    ) / 5 > R(".58")
    assert (R(".84") - R(".34") * R(".113") * 2) * 3 - 1 - R(".02") * R(".113") > 1
    net = R(".303") - R(".015") - R(".018") - R(".33") ** 2 / R(".57")
    assert net > R(".07")
    assert 1 + R(".113") * R(".073") < R("1.01")
    assert R(".07") > 2 * R(".03") * R("1.01") ** 2
    assert R(".01") > 2 * R(".03") * R(".113") ** 2 * t**2
    assert R(".015") * 6 * ((h - 1) / h) ** 2 / R("1.51") ** 2 > R(".03")
    print("residual", err.str(9), "net", net.str(9))


if __name__ == "__main__":
    windows()
    gap()
