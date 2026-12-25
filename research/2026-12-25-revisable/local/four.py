"""The fourth application of local.cpp. The donor rule has not changed."""
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from arrival import HERE, pitch

WORDS = ((17, "11213112313"), (17, "11312112313"), (32, "32113121123"), (32, "321121311231"))
EXTRA = [
    (310013, 32), (1059507, 205), (1059508, 205), (1060344, 205),
    (1060345, 205), (1061073, 206), (1061182, 205), (1061183, 205),
    (1062277, 205), (1062278, 205), (1075854, 206), (1075855, 206),
    (1081288, 206), (1081289, 206), (1082127, 206), (1092007, 197),
    (1094702, 205), (1094703, 205), (1095539, 205), (1095540, 205),
    (1095541, 205), (1096377, 205), (1096378, 205), (1097472, 205),
    (1097473, 205), (1100282, 183), (1102377, 183), (1103921, 205),
    (1103922, 205), (1104197, 204), (1104198, 204), (1105871, 204),
    (1106692, 205), (1108123, 205), (1108124, 205), (1109215, 204),
    (1111049, 206), (1111050, 206), (1112714, 204), (1112715, 204),
    (1113133, 204), (1113134, 204), (1115228, 204), (1115229, 204),
    (1115647, 204), (1115648, 204), (1116484, 206), (1117322, 206),
    (1117323, 206), (1118417, 206), (1118996, 204), (1118997, 204),
    (1124578, 154), (1124578, 155), (1124579, 154), (1124585, 150),
    (1124864, 204), (1124865, 204), (1124866, 204), (1126239, 161),
    (1126240, 160), (1126240, 161), (1345069, 56), (1346326, 56),
    (1371954, 19),
]
LOWER = Fraction("4.31180159050316831821970")


def compact(result):
    """Keep the last small lists in full and commit to each long list by SHA-256."""
    for phase in result["strategy"]["passes"]:
        if len(phase["verified"]) > 16:
            verified = phase.pop("verified")
            encoded = json.dumps(verified, separators=(",", ":")).encode("ascii")
            phase["verified_count"] = len(verified)
            phase["verified_sha256"] = sha256(encoded).hexdigest()
    return result


def check(root, proof):
    return pitch.check(root, proof, words=WORDS, extra=EXTRA, lower=LOWER,
                       source=HERE / "local.cpp")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    with TemporaryDirectory() as directory:
        dest = Path(directory)
        result = check(dest, pitch.replay.replay(dest, early=True))
        print(json.dumps(compact(result), indent=2))
