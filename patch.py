"""Exact geometry with ball arithmetic for finite-patch classification error."""

import argparse
from itertools import product
from flint import arb, ctx


def need(condition, msg):
    if not condition:
        raise ArithmeticError(msg)


def shift(x):
    k = int(round(float(x)))
    v = x - k
    need(abs(v) < arb(1) / 2, "ambiguous lift")
    return v


def integrate(R, precision=128, coarse=None):
    ctx.prec = precision
    alpha = (arb(5).sqrt() - 1) / 2
    r = arb(1) / 8
    tau = 2 * arb.pi()
    pairs = list(product(range(-R, R + 1), repeat=2))
    pairs.remove((0, 0))
    pairs.insert(0, (0, 0))
    coords = [(i * alpha, j * alpha) for i, j in pairs]
    records = {}
    splits = 0

    def credit(pattern, sign, x, y, a, b, dx, dy):
        if not pattern:
            return
        anchor = (pattern & -pattern).bit_length() - 1
        u, v = coords[anchor]
        px, py = shift(x - u), shift(y - v)
        need(px * px + py * py < 4 * r * r, "anchor too far")
        part = (r * r * (b - a) + r * (px * dy - py * dx)) / 2
        records[pattern] = records.get(pattern, arb(0)) + sign * part

    for i, (x, y) in enumerate(coords):
        # Angles run from zero to one full turn.
        inside = 0
        events = []
        for j, (u, v) in enumerate(coords):
            if i == j:
                continue
            px, py = shift(u - x), shift(v - y)
            D = px * px + py * py
            if D > 4 * r * r:
                continue
            need(D > 0 and D < 4 * r * r, "distance comparison")
            bit = 1 << j
            if 2 * r * px > D:
                inside |= bit
            else:
                need(2 * r * px < D, "ambiguous initial ray")
            scale = (r * r / D - arb(1) / 4).sqrt()
            for z in [scale, -scale]:
                dx, dy = (px / 2 - z * py) / r, (py / 2 + z * px) / r
                angle = arb.atan2(dy, dx)
                if angle < 0:
                    angle += tau
                need(0 < angle < tau, "bad polar angle")
                events.append((angle, dx, dy, bit))
        start = inside
        events.sort(key=lambda e: float(e[0]))
        splits += len(events)
        a, ax, ay = arb(0), arb(1), arb(0)
        for b, bx, by, bit in events + [(tau, arb(1), arb(0), 0)]:
            need(a < b, "uncertified order")
            credit(inside | (1 << i), 1, x, y, a, b, bx - ax, by - ay)
            credit(inside, -1, x, y, a, b, bx - ax, by - ay)
            inside ^= bit
            a, ax, ay = b, bx, by
        need(start == inside, "sweep failed")
    need(all(v > 0 for v in records.values()), "cell sign unresolved")
    total = sum(records.values())
    records[0] = 1 - total
    need(records[0] > 0 or records[0].contains(0), "full coverage check")
    occ = {k - 1: v for k, v in records.items() if k & 1}
    need(sum(occ.values()).overlaps(arb.pi() * r * r), "target area")
    need(
        sum(k.bit_count() * v for k, v in records.items()).overlaps(
            len(coords) * arb.pi() * r * r
        ),
        "occupation sum",
    )
    error = sum(v.min(records.get(k, arb(0))) for k, v in occ.items())
    need(error > 0, "error unresolved")
    if coarse is not None:
        need(0 <= coarse < R, "require 0 <= coarse < R")
        mask = sum(
            1 << j
            for j, (a, b) in enumerate(pairs)
            if j and max(abs(a), abs(b)) <= coarse
        )
        decisions = {}
        for word in {key & ~1 for key in records}:
            vote = records.get(word | 1, arb(0)) - records.get(word, arb(0))
            if word == 0 and 1 not in records:
                # No target-positive area; the all-empty word may have zero area.
                label = False
            else:
                need(vote > 0 or vote < 0, "unresolved vote")
                label = vote > 0
            need(decisions.setdefault(word & mask, label) == label, "conflicting votes")
        print("certified plateau", coarse, R, "groups", len(decisions))
    return error, len(records) - 1, splits // 4


def main():
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("R", nargs="+", type=int)
    arg.add_argument("--bits", type=int, choices=(96, 128, 192, 256), default=128)
    arg.add_argument("--below", help="strict rational upper bound for M times error")
    arg.add_argument(
        "--plateau", type=int, help="check identical optimal risk down to this radius"
    )
    opt = arg.parse_args()
    from fractions import Fraction

    for R in opt.R:
        if R < 1:
            arg.error("positive R required")
        err, count, intersections = integrate(R, opt.bits, opt.plateau)
        M = 4 * R * (R + 1)
        print(R, count, intersections, err.str(16), (M * err).str(16), flush=True)
        if opt.below and not (M * err < arb(str(Fraction(opt.below)))):
            arg.error("strict bound not certified")


if __name__ == "__main__":
    main()
