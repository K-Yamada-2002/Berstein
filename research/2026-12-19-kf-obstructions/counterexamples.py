"""Check the original two local counterexamples on the eight extracted rows."""
from fractions import Fraction as F
from functools import lru_cache
import json

from endpoint import LANGUAGE as KF


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def parse_pair(text):
    left, right = text.split("|", 1)
    return tuple(map(int, left)), tuple(map(int, right))


def cf(digits):
    value = F(0)
    for digit in reversed(digits):
        value = 1 / (digit + value)
    return value


def valid_prefix(prefix):
    return (all(d in (1, 2, 3) for d in prefix)
            and all(prefix[i:i + 3] != (1, 3, 1)
                    for i in range(len(prefix) - 2)))


@lru_cache(None)
def extremum_bracket(prefix, maximize):
    """Rationally enclose the min/max legal tail after ``prefix``."""
    require(valid_prefix(prefix), "invalid or forbidden prefix")
    memory, parity = prefix[-2:], (len(prefix) + 1) % 2
    seen, extension = {}, []
    while (memory, parity) not in seen:
        seen[memory, parity] = len(extension)
        choices = [d for d in (1, 2, 3)
                   if memory + (d,) != (1, 3, 1)]
        require(2 in choices, "no guaranteed infinite continuation")
        digit = min(choices) if (parity == 1) == maximize else max(choices)
        extension.append(digit)
        memory, parity = (memory + (digit,))[-2:], 1 - parity
    start = seen[memory, parity]
    transient, period = tuple(extension[:start]), tuple(extension[start:])
    require(bool(period), "eventually periodic extremizer has empty period")
    digits = prefix + transient + period * 24
    a, b = cf(digits), cf(digits + (period[0],))
    return min(a, b), max(a, b)


def hull(core):
    """Outer rational brackets for the hull of the two-cylinder sum."""
    return tuple(tuple(sum(pair) for pair in zip(
        extremum_bracket(core[0], maximize),
        extremum_bracket(core[1], maximize),
    )) for maximize in (False, True))


def cf_parameters(prefix):
    previous, current = 0, 1
    for digit in prefix:
        previous, current = current, digit * current + previous
    return current, F(previous, current)


def audit_case(data, route_ids, extensions, expected_cores, witness, guards):
    header = data["header"]
    rows = {r["id"]: r for r in data["rows"]}
    assert set(rows) == set(route_ids)
    require(header is not None and len(rows) == len(route_ids),
            "catalog header or route row missing")
    require(header["model"] == {
        "core_mode": "strict", "tail_alphabet": [1, 2, 3],
        "successor_alphabet": [1, 2, 3],
        "forbidden_left": [[1, 3, 1]],
        "forbidden_right": [[1, 3, 1]],
    }, "catalog is not the expected K_F model")

    core = parse_pair(header["root"])
    stalls = (0, 0)
    route = []
    for index, row_id in enumerate(route_ids):
        row = rows[row_id]
        require("|".join("".join(map(str, side)) for side in core)
                == expected_cores[index], "route reached an unexpected core")
        require(valid_prefix(core[0]) and valid_prefix(core[1]),
                "route prefix violates the K_F language")
        assert row["local_ok"] and set(row["menu"]) == {a["extension"] for a in row["children"]}
        state = json.loads(row["key"])
        assert state["dfa"] == [["B1-left/B2-right", *(list(KF.scan(w)) for w in core)]]
        assert state["stalls"] == list(stalls)
        require(state["parity"] == [len(core[0]) % 2, len(core[1]) % 2],
                "route parity does not match stored chart")
        suffix_len = header["suffix_length"]
        require(state["suffix_left"] == list(core[0][-suffix_len:])
                and state["suffix_right"] == list(core[1][-suffix_len:]),
                "route suffix does not match stored chart")
        require(row["stalls"] == list(stalls), "route stall counters mismatch")

        ql, rl = cf_parameters(core[0])
        qr, rr = cf_parameters(core[1])
        lam = F(ql * ql, qr * qr)
        rbox = tuple(tuple(map(F, row[key]))
                     for key in ("r_left", "r_right"))
        lbox = tuple(map(F, row["lambda"]))
        require(all(lo <= value <= hi for value, (lo, hi)
                    in zip((rl, rr, lam), (*rbox, lbox))),
                "concrete state falls outside stored chart box")

        base = F(header["lambda_base"])
        k = state["lambda_bin"]
        assert base == F(3, 2) and base**k <= lam <= base**(k+1)
        route.append({"row_id": row_id, "core": expected_cores[index]})
        if index + 1 < len(route_ids):
            extension_text = extensions[index]
            extension = parse_pair(extension_text)
            next_row = rows[route_ids[index + 1]]
            require(any(edge["extension"] == extension_text
                        and edge["target_key"] == next_row["key"]
                        for edge in row["children"]),
                    "catalog is missing the concrete route edge")
            require(extension_text in row["local_result"]["connected_component"],
                    "route extension is outside the stored selected component")
            core = core[0] + extension[0], core[1] + extension[1]
            stalls = ((0, stalls[1] + 1) if extension[0]
                      else (stalls[0] + 1, 0))

    parent = hull(core)
    row = rows[route_ids[-1]]
    assert row["menu"] == (["1|", "2|", "3|"] if witness == F(13, 10)
                            else ["|1", "|2", "|3"])
    children = {}
    for extension_text in row["menu"]:
        ext = parse_pair(extension_text)
        children[extension_text] = hull((core[0] + ext[0], core[1] + ext[1]))
    require(parent[0][1] < witness < parent[1][0],
            "witness is not strictly inside the parent hull")
    require(all(witness < item[0][0] or item[1][1] < witness
                for item in children.values()),
            "witness belongs to at least one selected child hull")
    lower = [item for item in children.values() if item[1][1] < witness]
    upper = [item for item in children.values() if witness < item[0][0]]
    require(lower and upper, "counterexample does not have children on both sides")
    require(max(item[1][1] for item in lower) < guards[0] < witness < guards[1]
            < min(item[0][0] for item in upper),
            "rational gap guards failed")

    return {"route": route, "point": str(witness), "guards": list(map(str, guards))}
