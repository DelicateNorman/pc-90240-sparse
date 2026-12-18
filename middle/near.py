"""Direct interval verification on the two angular variables. No interpolation."""

from flint import arb as R, ctx

ctx.prec = 160


def remainder(x):
    # Monotone increasing by the integral form of Taylor's formula.
    if abs(x) < R("1e-12"):
        return (-R("1e-12")).exp() / 2
    return (x.exp() - 1 - x) / x**2


def direct(a=256, n=256):
    step = R.pi() / (3 * a)
    small = R(1)
    limits = []
    for i in range(n):
        s = R("1.54") * R(i).union(R(i + 1)) / n
        k = 1 / R("10.88")
        if i:
            k = k.min(R(".085") * n / (R("1.54") * i))
        p = (R("1.54") * (i + 1) / n) ** 2 * k
        # upper bound for ((1+.11*s^2)*exp(k*s^2)-1)/s^2
        limits.append((s, R(".11") * p.exp() + (p.exp() - 1) * k / p))
    for j in range(a):
        theta = step * R(j).union(R(j + 1))
        d = [(theta + k * R.pi() * 2 / 3).cos() for k in range(3)]
        for i, (s, ub) in enumerate(limits):
            # exp(-s*d) = 1-s*d + s^2*d^2*remainder(-s*d).
            # The exact sum of the three linear terms is zero.
            gap = sum(z**2 * remainder((-z * s).lower()) for z in d) / 3 - ub
            assert gap > 0, (i, j, gap)
            small = small.min(gap.lower())
    print("direct angular boxes", a * n, "smallest lower margin", small.str(9))


if __name__ == "__main__":
    direct()
