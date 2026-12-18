"""Exact rational sufficient tests for the global comparison, h >= 18."""

from fractions import Fraction as R
from check import expminus


def em(x):
    return expminus(R(x), 84)[1]


def ep(x):
    return 1 / expminus(R(x), 84)[0]


def on_shells():
    h = R(18)
    q = em(9)
    a = 17 * q
    # Compare the non-nearest weighted tail to (h-1)q, or to q.
    ratio = 96 * h * em(h)
    assert ratio < R(".00003") and ratio / 17 < R(".00001")
    assert 6 + ratio < R("2.45")**2
    assert (R(6) + ratio / 17) * 17 * q < R(".0127")
    assert (R(6) + ratio / 17) * q < R(".00075")
    assert R("2.45") * q < R(".00031")
    assert R("1.001")**2 > 1 + R(".00075")
    assert R("1.007")**2 > 1 + R(".0127")
    gram = (2*R(".00075") + R(".00031")**2
            + R("1.007")*(R(".064")*R("1.001") + R(".00031")))
    print("inverse defect", float(gram), "tail/q", float(ratio))
    assert gram < R(".067")
    assert R("1.2") * (R("2.45") * a + R("1.27") * R(".007")**2) < R(".007")
    assert R("1.001") / (1 - R(".47")*R(".007")) < R("1.02")
    err = R(".067") + (R("1.52")*R(".47")+R(".80"))*R("1.02")**2*R(".007")
    assert err < R(".079")
    assert 6 > (2*(1 + err))**2
    assert err + R(".00001")/2 < R(".08")
    assert R("2.67")**2 * R(".92")**2 > 6
    assert R("2.67")*a < R(".006")
    assert R("2.67")*17*a < R(".1")
    assert R(".46")*R("1.02")**2 / 12 < R(".04")
    assert (R("2.45")*R(".000124") + R(".04")*R(".006")**2) / 2 < R(".001")
    assert q < R(".000124")
    assert (R("2.45")*R("1.08")/R("2.449") + R(".04")*R(".1"))/2 < R(".55")
    assert R("2.449")**2 < 6
    cost = R("2.67")*R("2.45")/4 + R(".01")*R("2.67")**3*h**2*q
    print("photon upper factor", float(cost))
    assert cost < R("1.66")
    assert R(13,12)*R(".55")/17 * (1+(R("1.02")*R(".006")/12)**2) < R(".189")**2


def far():
    # x in [0,12], then x in [12, h-1.65].
    assert ep(12) * 4 * R("1.85") * 18 * em(18) < 1
    d = R(".85")
    assert 12*d*em(6)+R(".4")*12*em(12) < R(".03")
    assert 1/(1-R(".03")/2) < R("1.02")
    assert d - d**2 * R("1.02") * (R(".5")+R(1,12)) > R(".4")
    assert R(".4")*(1-R("1.65")/18)/em("1.65") > R("1.85")
    p = 1-R("1.65")/18
    t = R(".24")
    assert p**2 > R(3,4)
    assert p*p - R(3,4) > (2*p-R(3,2)*(1+t**2/2))**2
    assert R("1.65")/(1-t) < R("2.2")
    print("far comparison and reduced shape OK")


def squeezed():
    h = R(18)
    t = R(".24")
    assert ep(t) < 1 + R("1.14")*t and 1/ep(t) > R(".78")
    assert R(".78")*h >= 14 and R(".78")*R(3,4) > R(".58")
    # Each far shell costs <= 6*l*y^2*exp(-y/2) for y = .58 h l^2.
    y = R(".58")*h*4
    ratio = R(3,2)**5 * em(R(".58")*h*5/2)
    assert ratio < R(".001")
    tail = 12 * y**2 * em(y/2)/(1-R(".001"))
    assert 1+6*14**2*em(7)/2 + tail < R("1.25")**2
    assert 12 * y**2 * em((y-h)/2) / (1-R(".001")) < R(".02") * (h-1)
    print("deformed second derivative tail",float(tail))
    assert tail < R(".001")
    assert (R(".78")-R(".34")*R(".006")*2)*3 - 1 - R(".000006") > 1
    assert R(".78") - R(".2") - R(".34")*R(".006")*R(7,5) - R(".000006")/5 > R(".57")
    assert R(1,8) < R(".354")**2
    assert R(14**2*2 + 720, 4**6) < R(".53")**2
    assert R(".46")*R("1.02")+R(".001")*R("1.02")/12 < R(".47")
    assert R("1.014")*R("1.02")/12 < R(".087")
    assert R(".087")/8 + R(".47")*R(".53")*t/3 < R(".035")
    assert R("1.14")*R(".189") + R(".354")*(R("1.25")+R(".001"))/R("2.236") < R(".415")
    assert R("2.236")**2 < 5
    gain = R(".92")*R(".11")*h/4
    net = gain - R(".005") - R(".035") - R(".415")**2/R(".55")
    print("closest-orbit gain and net",float(gain),float(net))
    assert net > R(".09")
    assert 1 + R("1.02")*R(".006")/12 < R("1.01")
    assert R(".09") > 2 * R(".04") * R("1.01")**2
    assert R(".02") > 2 * R(".04") * R(".006")**2 * t**2
    assert R(".04") / 2 * 6 * R(17,18)**2 / R("1.08")**2 > R(".07")


if __name__ == "__main__":
    on_shells()
    far()
    squeezed()
