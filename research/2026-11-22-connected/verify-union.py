"""Combine exact intervals emitted by successful verifiers, not raw JSON claims."""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path


def require(test, message):
    if not test:
        raise SystemExit(message)


def rows(log, key, expected):
    records = []
    for line in Path(log).read_text().splitlines():
        if not line.startswith('{'):
            continue
        try:
            value = json.loads(line)
        except json.JSONDecodeError:
            continue  # The machine reports can also be pretty-printed.
        if isinstance(value, dict) and value.get('passed') is True and key in value:
            require(value[key], f'Empty accepted {key} in {log}')
            records.append(value[key])
    require(len(records) == expected, f'Expected {expected} accepted {key} records in {log}; found {len(records)}')
    return records


def band(lo, hi, scale=1):
    a, b = Q(lo)/scale, Q(hi)/scale
    require(a < b, f'Invalid band [{a},{b}]')
    return a, b


def scaled(records):
    return [band(lo, hi, 10**8) for record in records for lo, hi, count in record
            if check_count(count)]


def check_count(count):
    require(type(count) is int and count > 0, 'A band was not checked against a nonempty chain')
    return True


def union(bands):
    intervals = []
    for lo, hi in sorted(bands):
        if intervals and lo <= intervals[-1][1]:
            intervals[-1] = intervals[-1][0], max(hi, intervals[-1][1])
        else:
            intervals.append((lo, hi))
    return intervals


base_log, reuse_log, twofour_log = sys.argv[1:]
base = [band(*record) for record in rows(base_log, 'interval', 1)]
reuse = scaled(rows(reuse_log, 'intervals', 4))
twofour = scaled(rows(twofour_log, 'intervals', 1))
require(base == [band('4.51050494','4.51125527')], 'Original graft endpoint mismatch')
require(union(reuse) == [band('4.50720882','4.51050429'), band('4.51050436','4.51125526')],
        'Reuse output does not give the expected two components')
require(twofour == [band('4.51050429','4.51050436')], 'Double-four bridge endpoint mismatch')

replayed = union(base + reuse + twofour)
require(replayed == [band('4.50720882','4.51125527')], f'Unexpected replayed union: {replayed}')
upstream = band('4.51104888','4.52')
connected = union(replayed + [upstream])
require(connected == [band('4.50720882','4.52')], f'Unexpected union with pinned upstream: {connected}')
print(json.dumps({
    'passed': True,
    'replayed_markov_union': ['4.50720882','4.51125527'],
    'pinned_upstream_interval_not_rerun': ['4.51104888','4.52'],
    'connected_markov_union': ['4.50720882','4.52'],
    'lagrange_membership': 'See ../2026-11-22-twofour/LAGRANGE.md for the analytic argument.',
}))
