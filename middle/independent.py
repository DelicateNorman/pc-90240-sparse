"""Direct number basis diagnostics; symbolic selection is not used for the first path."""

from mpmath import mp

mp.dps = 70


def response(h, angle):
    # Accumulate all six directions, including their phases.
    p = mp.exp(2j * angle)
    levels = 126
    g = [mp.mpc(0) for _ in range(levels)]
    f = [mp.mpc(0) for _ in range(levels)]
    for j in range(6):
        z = mp.sqrt(h) * mp.expjpi(mp.mpf(j) / 3)
        row = [mp.exp(-h / 2) / mp.sqrt(6)]
        for n in range(1, levels):
            row.append(row[-1] * z / mp.sqrt(n))
        # W_z |2> = (a^dagger - conjugate(z))^2 g_z / sqrt(2)
        once = [mp.sqrt(n) * row[n - 1] - z.conjugate() * row[n] for n in range(levels)]
        for n in range(levels):
            g[n] += row[n]
            f[n] += (mp.sqrt(n) * once[n - 1] - z.conjugate() * once[n]) / mp.sqrt(2)
    ans = 0
    for n in range(120):
        entry = -p * f[n] / mp.sqrt(8)
        if n > 2:
            entry -= p * mp.sqrt(n * (n - 1)) * g[n - 2] / (2 * (n - 2))
        entry -= p.conjugate() * mp.sqrt((n + 1) * (n + 2)) * g[n + 2] / (2 * (n + 2))
        ans += abs(entry) ** 2 / (2 * n + 1)
    return mp.sqrt(ans), g


def compare():
    import orbit
    from flint import arb as R

    num = 0
    for label in ("10.88", "11", "11.75", "12", "13.572", "14", "15.125", "17", "18"):
        h = mp.mpf(label)
        d, v, r = orbit.moment(R(label))
        for ang in [0, mp.pi / 6, mp.pi / 7]:
            norm, g = response(h, ang)
            assert abs(norm**2 - mp.mpf(r.mid().str(36, radius=False))) < mp.mpf(
                "1e-30"
            )
            num += 1
        for m in (3, 4):
            target = orbit.column(R(label), m).mid().str(34, radius=False)
            z = mp.sqrt(h * m) * mp.expjpi(mp.mpf(1) / 6 if m == 3 else mp.mpf(1) / 3)
            val = mp.exp(-h * m / 2)
            dot = 0
            for n in range(1, 126):
                val = val * z / mp.sqrt(n)
                dot += val.conjugate() * g[n] / n
            assert abs(dot * (m * h - 1) - mp.mpf(target)) < mp.mpf("1e-25")
    print(num, "six-direction response comparisons and 18 off-orbit entries OK")


if __name__ == "__main__":
    compare()
