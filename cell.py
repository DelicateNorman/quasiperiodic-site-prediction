"""Illustration only: simulate the zero cell; estimate a median loss and calibrate it."""

from math import cos, sin, pi, sqrt, hypot, isclose
from random import Random
from statistics import mean, stdev
import argparse


def clip(poly, a, b, h):
    out = []
    x, y = poly[-1]
    d = a * x + b * y - h
    for u, v in poly:
        e = a * u + b * v - h
        if (d <= 0) != (e <= 0):
            f = d / (d - e)
            out.append((x + f * (u - x), y + f * (v - y)))
        if e <= 0:
            out.append((u, v))
        x, y, d = u, v, e
    return out


def sample(rng, B=2):
    lines = []
    while True:
        poly = [(-B, -B), (B, -B), (B, B), (-B, B)]
        k = 0
        while True:
            if k == len(lines):
                h = lines[-1][-1] if lines else 0.0
                h += rng.expovariate(4 * pi)
                angle = 2 * pi * rng.random()
                lines.append((cos(angle), sin(angle), h))
            a, b, h = lines[k]
            if h > max(hypot(x, y) for x, y in poly):
                if all(max(abs(x), abs(y)) < B * (1 - 1e-12) for x, y in poly):
                    return poly
                break
            poly = clip(poly, a, b, h)
            k += 1
        B *= 2


def measure(poly):
    area = m = 0.0
    if poly:
        x, y = poly[-1]
        for u, v in poly:
            z = x * v - y * u
            area += z
            m += z * (x + u)
            x, y = u, v
    return area / 2, m / 6


def loss(poly, audit=False):
    A, m = measure(poly)
    assert A > 0
    xs = sorted(x for x, y in poly)
    lo, hi = xs[0], xs[-1]
    for k in range(52):
        z = (lo + hi) / 2
        p, q = measure(clip(poly, 1, 0, z))
        if p < A / 2:
            lo = z
        else:
            hi = z
    value = (m - 2 * q + (2 * p - A) * z) / A
    assert abs(p / A - 0.5) < 1e-9 and value > 0
    if audit:
        ends = sorted(xs + [z])
        alt = 0.0
        for left, r in zip(ends, ends[1:]):
            for f in (-1 / sqrt(3), 1 / sqrt(3)):
                x = (left + r + f * (r - left)) / 2
                w = measure(clip(poly, 1, 0, x))[0] / A
                alt += (r - left) * min(w, 1 - w) / 2
        assert isclose(alt, value, rel_tol=1e-9, abs_tol=1e-11)
    return A, 2 * pi * value


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--count", type=int, default=20000)
    parser.add_argument("--seed", type=int, default=2812)
    args = parser.parse_args()
    generator = Random(args.seed)
    A, V = zip(*(loss(sample(generator), i < 256) for i in range(args.count)))
    for name, data in (("area", A), ("scaled error", V)):
        print(name, "mean", mean(data), "empirical SE", stdev(data) / sqrt(len(data)))
    print("reference mean area", pi / 8)
