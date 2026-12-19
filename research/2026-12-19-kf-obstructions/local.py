#!/usr/bin/env python3
"""Independent exact replay of a full-word generalized-T local cover.

This verifier uses only the standard library.  It deliberately does not import
``search.py`` or the certificate generator.  All endpoint brackets, child
legality, extremal-tail anchors, and both inequalities in each interval
intersection are recomputed with rational arithmetic.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q
from pathlib import Path


ORIENTATIONS = ((2, 3), (3, 2))
FORBIDDEN = (1, 3, 1)
PERIOD_REPETITIONS = 192


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def qtext(value: Q) -> str:
    return f"{value.numerator}/{value.denominator}"


def prefix_avoids_131(word: tuple[int, ...]) -> bool:
    return (all(type(d) is int and 1 <= d <= 3 for d in word)
            and all(word[i : i + 3] != FORBIDDEN for i in range(len(word) - 2)))


def respects_bound(word: tuple[int, ...], bound: int) -> bool:
    return all(digit <= bound for digit in word)


def cf_cylinder(word: tuple[int, ...]) -> tuple[Q, Q]:
    """Exact cylinder enclosure for every continuation in (0,1)."""
    p_nm2, p_nm1 = 0, 1
    q_nm2, q_nm1 = 1, 0
    for digit in (0, *word):
        p_nm2, p_nm1 = p_nm1, digit * p_nm1 + p_nm2
        q_nm2, q_nm1 = q_nm1, digit * q_nm1 + q_nm2
    endpoint0 = Q(p_nm1, q_nm1)
    endpoint1 = Q(p_nm1 + p_nm2, q_nm1 + q_nm2)
    return min(endpoint0, endpoint1), max(endpoint0, endpoint1)


def next_forbidden_state(state: tuple[int, ...], digit: int):
    extended = state + (digit,)
    if len(extended) >= 3 and extended[-3:] == FORBIDDEN:
        return None
    return extended[-2:]


def extremal_tail(prefix: tuple[int, ...], max_digit: int, want_max: bool):
    """Return the preperiod and period of the exact greedy CF extremum."""
    state = prefix[-2:]
    position = len(prefix) + 1  # next continued-fraction position, 1-based
    seen: dict[tuple[tuple[int, ...], int], int] = {}
    tail: list[int] = []
    while (state, position % 2) not in seen:
        seen[(state, position % 2)] = len(tail)
        choices = []
        for digit in range(1, max_digit + 1):
            next_state = next_forbidden_state(state, digit)
            if next_state is not None:
                choices.append((digit, next_state))
        require(bool(choices), "extremum state has no infinite continuation")

        odd_position = position % 2 == 1
        choose_small = want_max == odd_position
        digit, state = min(choices) if choose_small else max(choices)
        tail.append(digit)
        position += 1

    cycle_start = seen[(state, position % 2)]
    preperiod = tuple(tail[:cycle_start])
    period = tuple(tail[cycle_start:])
    require(bool(period), "extremal continuation did not become periodic")
    return preperiod, period


def extremum_bracket(prefix: tuple[int, ...], max_digit: int, want_max: bool):
    preperiod, period = extremal_tail(prefix, max_digit, want_max)
    finite_word = prefix + preperiod + period * PERIOD_REPETITIONS
    return cf_cylinder(finite_word)


def alphabet_hull(prefix: tuple[int, ...], max_digit: int):
    low = extremum_bracket(prefix, max_digit, False)
    high = extremum_bracket(prefix, max_digit, True)
    require(low[0] <= high[1], "empty continued-fraction cylinder hull")
    return low, high


def live_assignments(left: tuple[int, ...], right: tuple[int, ...]):
    rows = []
    for bounds in ORIENTATIONS:
        max_left, max_right = bounds
        if not (respects_bound(left, max_left) and respects_bound(right, max_right)):
            continue
        left_low, left_high = alphabet_hull(left, max_left)
        right_low, right_high = alphabet_hull(right, max_right)
        rows.append(
            {
                "orientation": bounds,
                "lower": (left_low[0] + right_low[0], left_low[1] + right_low[1]),
                "upper": (left_high[0] + right_high[0], left_high[1] + right_high[1]),
            }
        )
    return rows


def hull_bounds(left: tuple[int, ...], right: tuple[int, ...]):
    rows = live_assignments(left, right)
    require(bool(rows), "empty full-word T interval")
    lower = (
        min(row["lower"][0] for row in rows),
        min(row["lower"][1] for row in rows),
    )
    upper = (
        max(row["upper"][0] for row in rows),
        max(row["upper"][1] for row in rows),
    )
    return (lower, upper), rows


def endpoint_candidates(rows, want_max: bool):
    key = "upper" if want_max else "lower"
    result = []
    for row in rows:
        lo, hi = row[key]
        could_be_global = True
        for other in rows:
            if other is row:
                continue
            other_lo, other_hi = other[key]
            if (want_max and other_lo > hi) or (not want_max and other_hi < lo):
                could_be_global = False
                break
        if could_be_global:
            result.append(row["orientation"])
    return result


def endpoint_prefix(prefix: tuple[int, ...], max_digit: int, want_max: bool, length: int):
    preperiod, period = extremal_tail(prefix, max_digit, want_max)
    return (preperiod + period * (length + 2))[:length]


def anchored(parent, extension, orientations, want_max: bool) -> bool:
    left, right = parent
    ext_left, ext_right = extension
    for max_left, max_right in orientations:
        if not (respects_bound(left + ext_left, max_left)
                and respects_bound(right + ext_right, max_right)):
            continue
        if (endpoint_prefix(left, max_left, want_max, len(ext_left)) == ext_left
                and endpoint_prefix(right, max_right, want_max, len(ext_right)) == ext_right):
            return True
    return False


def interval_intersects(first: tuple[Q, Q], second: tuple[Q, Q]) -> bool:
    """Closed intervals meet iff both directed endpoint inequalities hold."""
    return first[1] >= second[0] and second[1] >= first[0]


def width_bounds(prefix: tuple[int, ...]):
    minimum, maximum = alphabet_hull(prefix, 3)
    return maximum[0] - minimum[1], maximum[1] - minimum[0]


def ratio_bounds(left: tuple[int, ...], right: tuple[int, ...]):
    left_width = width_bounds(left)
    right_width = width_bounds(right)
    require(left_width[0] > 0, "left cylinder width is not certified positive")
    return right_width[0] / left_width[1], right_width[1] / left_width[0]


def has_shape(word: tuple[int, ...]) -> bool:
    return len(word) >= 2 or (bool(word) and word[0] >= 2)


def verify(path: Path, target: tuple[Q, Q] | None = None):
    cert = json.loads(path.read_text(encoding="utf-8"))
    require(
        cert.get("semantics") ==
        "full-word B1={3,4}, B2={4}; alphabet={1,2,3}; forbidden=131",
        "unexpected certificate semantics",
    )

    left, right = (tuple(side) for side in cert["parent"])
    require(prefix_avoids_131(left) and prefix_avoids_131(right),
            "parent contains the base forbidden word")
    parent_bounds, parent_rows = hull_bounds(left, right)
    parent_inner = (parent_bounds[0][1], parent_bounds[1][0])
    require(parent_inner[0] < parent_inner[1], "parent hull has no certified interior")

    minimum_orientations = endpoint_candidates(parent_rows, False)
    maximum_orientations = endpoint_candidates(parent_rows, True)
    require(len(minimum_orientations) == cert["left_endpoint_group_count"] == 1,
            "minimum endpoint orientation is not uniquely certified")
    require(len(maximum_orientations) == cert["right_endpoint_group_count"] == 1,
            "maximum endpoint orientation is not uniquely certified")

    children = []
    min_anchor = max_anchor = False
    ratio_window = tuple(Q(x) for x in cert["ratio_window"])
    for row in cert["chain"]:
        ext_left, ext_right = (tuple(side) for side in row["extension"])
        require(ext_left or ext_right, "successor is not proper")
        require(len(ext_left) + len(ext_right) <= cert["max_total_extension_length"],
                "successor exceeds total length limit")
        require(len(ext_left) <= cert["max_each_extension_length"]
                and len(ext_right) <= cert["max_each_extension_length"],
                "successor exceeds side length limit")
        child_left, child_right = left + ext_left, right + ext_right
        require([list(child_left), list(child_right)] == row["child"],
                "child prefix mismatch")
        require(prefix_avoids_131(child_left) and prefix_avoids_131(child_right),
                "successor creates the base forbidden word")
        require(has_shape(child_left) and has_shape(child_right),
                "successor violates the declared shape condition")

        ratio = ratio_bounds(child_left, child_right)
        require(ratio[0] >= ratio_window[0] and ratio[1] <= ratio_window[1],
                "child falls outside the declared ratio window")

        bounds, child_rows = hull_bounds(child_left, child_right)
        inner = (bounds[0][1], bounds[1][0])
        require(inner[0] < inner[1], "child hull has no certified interior")
        parent_orientations = {row["orientation"] for row in parent_rows}
        require(all(row["orientation"] in parent_orientations for row in child_rows),
                "a child uses an orientation absent from the parent")

        min_anchor |= anchored((left, right), (ext_left, ext_right), minimum_orientations, False)
        max_anchor |= anchored((left, right), (ext_left, ext_right), maximum_orientations, True)
        children.append(inner)

    require(bool(children), "no child intervals were certified")
    require(len(children) == len(cert["chain"]), "child menu reconstruction failed")
    require(min_anchor, "menu does not contain a child attaining the parent minimum")
    require(max_anchor, "menu does not contain a child attaining the parent maximum")
    for first, second in zip(children, children[1:]):
        require(interval_intersects(first, second),
                "adjacent menu intervals fail one of the two overlap inequalities")

    # Regression guard for the historical one-sided-OR bug.
    require(not interval_intersects((Q(0), Q(1)), (Q(2), Q(3))),
            "separated intervals were incorrectly classified as overlapping")
    require(interval_intersects((Q(0), Q(2)), (Q(1), Q(3))),
            "genuinely overlapping intervals were incorrectly rejected")
    if target is not None:
        require(parent_inner[0] < target[0] < target[1] < parent_inner[1],
                "target is not strictly inside the parent T hull")
        require(any(lo < target[0] < target[1] < hi for lo, hi in children),
                "target is not strictly inside any listed child T hull")
    return len(children), minimum_orientations[0], maximum_orientations[0]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--target-left", type=Q)
    parser.add_argument("--target-right", type=Q)
    args = parser.parse_args()
    if (args.target_left is None) != (args.target_right is None):
        parser.error("--target-left and --target-right must be supplied together")
    target = None
    if args.target_left is not None:
        if args.target_left >= args.target_right:
            parser.error("target interval must have positive length")
        target = (args.target_left, args.target_right)
    count, minimum, maximum = verify(args.certificate, target)
    print(f"independently verified {count} full-word T children")
    print("all successive child intervals satisfy both closed-overlap inequalities")
    print(f"parent endpoint orientations: min={minimum}, max={maximum}")
    if target is not None:
        print("target interval lies strictly inside the parent and a listed child T hull")


if __name__ == "__main__":
    main()
