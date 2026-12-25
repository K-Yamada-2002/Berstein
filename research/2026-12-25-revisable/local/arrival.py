"""Regenerate all marks and use repair on the old donor's actual preimage."""
from fractions import Fraction
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "pitch"))
import check as pitch

WORDS = (
    (17, "112131123132"),
    (30, "1321131211231"),
    (32, "3211312112313231"),
)
EXTRA = [(1346326, 56), (1345069, 56)]
LOWER = Fraction("4.31188997919404968327586")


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
