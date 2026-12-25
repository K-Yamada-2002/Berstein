"""The second application of local.cpp. The donor rule has not changed."""
from fractions import Fraction
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from arrival import HERE, pitch

WORDS = ((17, "11213112313"), (32, "321131211231"))
EXTRA = [(1346326, 56), (1345069, 56), (1092007, 197), (1102377, 183),
         (1124585, 150), (1100282, 183), (1371954, 19)]
LOWER = Fraction("4.31183527570757107595519")


def check(root, proof):
    return pitch.check(root, proof, words=WORDS, extra=EXTRA, lower=LOWER,
                       source=HERE / "local.cpp")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    with TemporaryDirectory() as directory:
        dest = Path(directory)
        result = check(dest, pitch.replay.replay(dest, early=True))
        print(json.dumps(result, indent=2))
