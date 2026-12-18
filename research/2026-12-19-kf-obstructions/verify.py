"""Recompute the KF certificates and compare to the committed exact receipt."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path

import counterexamples
import diagonal
import endpoint
import geometry
import local
import pressure
import transfer

HERE = Path(__file__).resolve().parent
CERT = HERE / "certificates"


def load(name):
    return json.loads((CERT / name).read_text())


def rejected_menus():
    return [
        counterexamples.audit_case(load("failed-11-12.json"),
            [0, 10, 105, 804], ["|2", "|1", "|3"],
            ["11|12", "11|122", "11|1221", "11|12213"],
            Q(13, 10), (Q(1293, 1000), Q(1312, 1000))),
        counterexamples.audit_case(load("failed-2-2.json"),
            [0, 4, 44, 289], ["2|", "1|", "3|"],
            ["2|2", "22|2", "221|2", "2213|2"],
            Q(41, 50), (Q(814, 1000), Q(833, 1000)))
    ]


def local_covers():
    result = {}
    for u, v in (("112", "122"), ("11", "12")):
        name = f"full_T_local_{u}_{v}_L5.json"
        cert = load(name)
        assert cert["parent"] == [list(map(int, side)) for side in (u, v)]
        assert cert["ratio_window"] == ["1/12", "12/1"]
        assert (cert["max_total_extension_length"], cert["max_each_extension_length"]) == (5, 4)
        count, *_ = local.verify(CERT / name)
        assert count == 2
        result[u+"/"+v] = [x["extension"] for x in cert["chain"]]
    return result


def replay():
    return {
        "certificate_sha256": {p.name: sha256(p.read_bytes()).hexdigest()
                               for p in sorted(CERT.glob("*.json"))},
        "thickness_KF": geometry.thickness(False),
        "thickness_K3": geometry.thickness(True),
        "restricted_returns": pressure.check(load("returns222.json")),
        "common_one": pressure.common_one(),
        "diagonal": diagonal.audit(),
        "mobius_identity_checks": geometry.correlations(),
        "rejected_menus": rejected_menus(),
        "local_covers": local_covers(),
        "endpoint": endpoint.replay(load("endpoint.json")),
        "cap_exclusions": geometry.cap_test(),
        "gaps": geometry.gaps(),
        "slice45": geometry.finite_slice(load("slice45.json")),
        "transfer": transfer.verify(),
    }


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--print", action="store_true", help="print a fresh receipt for review")
    args = parser.parse_args()
    computed = json.dumps(replay(), indent=2, sort_keys=True)
    if args.print:
        print(computed)
    elif computed != (HERE / "receipt.json").read_text().strip():
        raise SystemExit("KF receipt mismatch")
    else:
        print("KF checks passed, including the 17-ban endpoint replay. Interior remains open.")
