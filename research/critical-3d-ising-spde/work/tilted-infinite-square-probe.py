# /// script
# dependencies = ["python-flint"]
# ///
"""The hard spins live on infinite Z^3. Only the auxiliary Gaussian net is 4^3."""

from itertools import product
import math
from flint import arb, fmpq, fmpq_mat, ctx

ctx.prec = 144
SQUARE = (20, 24, 40, 36)  # (0,1,1),(0,2,1),(0,2,2),(0,1,2) in x-fastest order.
SIGNS = ((1, 1, 1, 1), (-1, 1, 1, 1), (-1, -1, 1, 1), (-1, 1, -1, 1))
LO = fmpq(21642, 100000)
HI = fmpq(22940, 100000)


def coefficients():
    n = 64
    xyz = [(i % 4, i // 4 % 4, i // 16) for i in range(n)]
    lap = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i):
            if sum(abs(a - b) for a, b in zip(xyz[i], xyz[j])) == 1:
                lap[i][i] += 1
                lap[j][j] += 1
                lap[i][j] -= 1
                lap[j][i] -= 1
    mass = [[fmpq(1, n)] * n, [fmpq(int(i in SQUARE), 4) for i in range(n)]]
    allm = []
    for p in mass:
        B = fmpq_mat(
            [
                [a + (p[i] if i == j else 0) for j, a in enumerate(row)]
                for i, row in enumerate(lap)
            ]
        )
        G = B.inv()

        def bilinear(a, b):
            return sum(
                v * G[i, j] * u
                for i, v in enumerate(a)
                if v
                for j, u in enumerate(b)
                if u
            )

        out = []
        for signs in SIGNS:
            m = sum(signs)
            v = [0] * n
            for i, z in zip(SQUARE, signs):
                v[i] = z
            w = [s - fmpq(m, n) for s in v]
            out.append((bilinear(v, v) / 2, bilinear(w, v), bilinear(w, w)))
        allm.append(out)
    flat, pi = allm
    assert (
        all(z[1] == z[2] > 0 for z in flat)
        and all(z[2] > 0 for z in pi)
        and pi[0][1] == 0
    )
    assert all(
        flat[i][2] > flat[i + 1][2]
        and flat[i][0] - pi[i][0] > flat[i + 1][0] - pi[i + 1][0]
        for i in range(3)
    )
    return [[tuple(map(arb, x)) for x in data] for data in allm]


C = coefficients()


def phi(z):
    return (1 + (z / arb(2).sqrt()).erf()) / 2


def hit(V, p):
    return [
        phi((C[0][r][2] / vp).sqrt() - b / (V * vp).sqrt())
        for r, (e, b, vp) in enumerate(C[p])
    ]


def bounds(a):
    return (
        math.nextafter(float(a.lower()), -math.inf),
        math.nextafter(float(a.upper()), math.inf),
    )


def universal():
    low = [1.0] * 4
    upper = [0.0] * 4
    for j in range(128):
        v = (4 + arb(12) * j / 128).union(4 + arb(12) * (j + 1) / 128)
        f = hit(v, 0)
        m = hit(v, 1)
        for i in range(4):
            lo, hi = bounds(m[i] - f[i])
            low[i] = min(low[i], lo)
            upper[i] = max(upper[i], hi)
    assert min(low) > 0
    return low, upper


def host_law(wired):
    """4 x 4 x 3 physical host, target central plaquette, optional common exterior spin."""
    width = 16
    n = 48
    digit = n + 2
    base = 1 << digit
    count = 1 << width
    horizontal = [
        (i, j)
        for i in range(width)
        for j in (i + 1, i + 4)
        if j < width and (j == i + 4 or i % 4 != 3)
    ]
    side = [int(i % 4 in (0, 3)) + int(i // 4 in (0, 3)) for i in range(width)]
    middle_cost = []
    side_partition = []
    for state in range(count):
        internal_cost = sum(((state >> i) ^ (state >> j)) & 1 for i, j in horizontal)
        boundary_cost = (
            sum(side[i] for i in range(width) if (state >> i) & 1) if wired else 0
        )
        middle_cost.append(internal_cost + boundary_cost)
        outer_face_cost = state.bit_count() if wired else 0
        side_partition.append(1 << (digit * (middle_cost[-1] + outer_face_cost)))

    # Each shift by one base digit adds the cost of one mismatched axial bond.
    for site in range(width):
        bit = 1 << site
        for block in range(0, count, 2 * bit):
            for state in range(block, block + bit):
                low, high = side_partition[state], side_partition[state + bit]
                side_partition[state] = low + (high << digit)
                side_partition[state + bit] = high + (low << digit)

    orbit_weights = [0] * 4
    for state, weight in enumerate(side_partition):
        marks = [(state >> i) & 1 for i in (5, 6, 10, 9)]
        n_marked = sum(marks)
        if n_marked in (0, 4):
            orbit = 0
        elif n_marked in (1, 3):
            orbit = 1
        else:
            orbit = 3 if marks[0] == marks[2] else 2
        orbit_weights[orbit] += (weight * weight) << (middle_cost[state] * digit)

    hist = []
    for packed_counts in orbit_weights:
        coefficients_by_cost = []
        while packed_counts:
            coefficients_by_cost.append(packed_counts & (base - 1))
            packed_counts >>= digit
        hist.append(coefficients_by_cost)
    assert [sum(row) for row in hist] == [(1 << n) * m // 16 for m in (2, 8, 4, 2)]
    return hist


def host_moments(hist, beta):
    t = (-2 * arb(beta)).exp()
    w = [sum(v * t**j for j, v in enumerate(row) if v) for row in hist]
    a, b, c, d = [v / sum(w) for v in w]
    return a - d, a + d - c, 1 - 2 * b


def outer(lo, hi, den=10**8):
    return (
        int((lo.lower() * den).floor().unique_fmpz()),
        int((hi.upper() * den).ceil().unique_fmpz()),
        den,
    )


def chunks(spec, n):
    lo, hi, den = spec
    return [
        arb(fmpq(lo * n + (hi - lo) * j, den * n)).union(
            arb(fmpq(lo * n + (hi - lo) * (j + 1), den * n))
        )
        for j in range(n)
    ]


def avg(w, v):
    # The floating center only tightens interval arithmetic. The expression
    # below is exactly the weighted mean for every choice of center.
    c = arb(sum(float(x) * float(y) for x, y in zip(w, v)) / sum(map(float, w)))
    return c + sum(x * (y - c) for x, y in zip(w, v)) / sum(w)


def finite_envelope(host, blocks=32):
    ranges = [chunks(h, blocks) for h in host]
    low = [1, 1, 1, 3, 16]
    high = [0, 0, 0, 0, 0]
    tested = kept = 0
    unit = arb(1) / 2 + arb(0, 0.5)
    for g, h, u in product(*ranges):
        tested += 1
        # GKS, the four-spin upper bound, and the four-site Lee-Yang discriminant.
        if h < g * g or u < g * g or u < h * h or u > 2 * g * g + h * h:
            continue
        V = 4 + 8 * g + 4 * h
        a = (1 + 4 * g + 2 * h + u) / 8
        b = (1 - u) / 2
        c = (1 - 2 * h + u) / 4
        d = (1 - 4 * g + 2 * h + u) / 8
        if V**2 < 128 * a or any(v < 0 or v > 1 for v in (a, b, c, d)):
            continue
        weights = [v.intersection(unit) for v in (a, b, c, d)]
        kept += 1
        probs = []
        for mode in (0, 1):
            tilt = [w * (z[0] / V).exp() for w, z in zip(weights, C[mode])]
            probs.append(avg(tilt, hit(V, mode)))
        # All four Ising sites retain their original infinite-volume law.
        full = [
            probs[0],
            probs[1],
            probs[1] - probs[0],
            3 - (4 * V + 192 * a) / V**2,
            V,
        ]
        for i, v in enumerate(full):
            l, r = bounds(v)
            low[i] = min(low[i], l)
            high[i] = max(high[i], r)
    assert kept and low[2] > 0
    return list(zip(low, high)), (kept, tested)


def diagonal_pulse(host, variance):
    """Enclose the response to equal ordinary fields on opposite plaquette sites."""
    nearest, diagonal, _ = host
    variance_lo, variance_hi = map(arb, variance)
    alpha_lo = 2 / variance_hi.sqrt()
    alpha_hi = 2 / variance_lo.sqrt()
    h_lo, h_hi = (arb(fmpq(x, diagonal[2])) for x in diagonal[:2])
    g_hi = arb(fmpq(nearest[1], nearest[2]))

    # The fractional loss increases with both the applied field and the
    # diagonal correlation. GKS gives 1 - 2g + h >= (1 - g)^2.
    def fractional_loss(alpha, diagonal_correlation):
        tanh = alpha.tanh()
        return 1 - tanh / (alpha * (1 + diagonal_correlation * tanh**2))

    loss_lo = fractional_loss(alpha_lo, h_lo)
    loss_hi = fractional_loss(alpha_hi, h_hi)
    transverse_variance_lo = 4 * (1 - g_hi) ** 2 / variance_hi
    return (bounds(loss_lo)[0], bounds(loss_hi)[1]), bounds(
        transverse_variance_lo * loss_lo
    )[0]


def run():
    print("universal conditional gains", universal(), flush=True)
    free = host_moments(host_law(False), LO)
    wired = host_moments(host_law(True), HI)
    host = [outer(a, b) for a, b in zip(free, wired)]
    print("host ranges", host, flush=True)
    certificate = finite_envelope(host)
    print("infinite-volume bounds", certificate, flush=True)
    print(
        "diagonal pulse: relative loss and absolute lower bound",
        diagonal_pulse(host, certificate[0][4]),
        flush=True,
    )
    weights = [arb(m) / 16 for m in (2, 8, 4, 2)]
    prob = []
    for p in (0, 1):
        tilt = [s * (z[0] / 4).exp() for s, z in zip(weights, C[p])]
        prob.append(avg(tilt, hit(arb(4), p)))
    print("independent-spin gain", bounds(prob[1] - prob[0]), flush=True)


if __name__ == "__main__":
    run()
