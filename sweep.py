"""Cross-check by a numerical vertical sweep in a square, without using circular fluxes."""

from collections import defaultdict
from itertools import product, combinations
from math import sqrt, asin, hypot
from patch import integrate

r = 1 / 8


def primitive(t):
    if abs(abs(t) - r) < 2.0e-13:
        t = r if t > 0 else -r
    return (t * sqrt(max(0, r * r - t * t)) + r * r * asin(t / r)) / 2


def sweep(R):
    points = list(product(range(-R, R + 1), repeat=2))
    points.remove((0, 0))
    points.insert(0, (0, 0))
    disks = []
    xs = [0.0, 1.0]
    for j, (s, t) in enumerate(points):
        for h, k in product(range(-1, 2), repeat=2):
            a = (s * (sqrt(5) - 1) / 2) % 1 + h
            b = (t * (sqrt(5) - 1) / 2) % 1 + k
            if not (-r <= a <= 1 + r and -r <= b <= 1 + r):
                continue
            disks.append((a, b, j))
            xs.extend([a - r, a + r])
            for end in (0, 1):
                if abs(b - end) < r:
                    z = sqrt(r * r - (b - end) ** 2)
                    xs.extend([a - z, a + z])
    for (a, b, j), (c, d, k) in combinations(disks, 2):
        L = hypot(a - c, b - d)
        if L < 2 * r:
            z = (b - d) * sqrt(r * r / L**2 - 1 / 4)
            xs.extend([(a + c) / 2 - z, (a + c) / 2 + z])
    xs = sorted(x for x in xs if 0 <= x <= 1)
    areas = defaultdict(float)
    for lo, hi in zip(xs, xs[1:]):
        if hi - lo < 1.0e-13:
            continue
        mid = (lo + hi) / 2
        code = 0
        segs = []
        for a, b, j in disks:
            if abs(mid - a) >= r:
                continue
            z = sqrt(r * r - (mid - a) ** 2)
            if abs(b) < z:
                code |= 1 << j
            for sign in (-1, 1):
                if 0 < b + sign * z < 1:
                    area = b * (hi - lo) + sign * (
                        primitive(hi - a) - primitive(lo - a)
                    )
                    segs.append((b + sign * z, area, j))
        last = 0
        for _, area, j in sorted(segs):
            areas[code] += area - last
            last = area
            code ^= 1 << j
        areas[code] += hi - lo - last
    assert abs(sum(areas.values()) - 1) < 1.0e-11
    return sum(min(v, areas.get(k - 1, 0)) for k, v in areas.items() if k & 1)


if __name__ == "__main__":
    for R in range(1, 8):
        value = sweep(R)
        difference = abs(value - float(integrate(R)[0]))
        print("sweep", R, value, difference, flush=True)
        assert difference < 1e-10
