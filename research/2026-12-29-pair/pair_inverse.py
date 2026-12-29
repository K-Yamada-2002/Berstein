"""Regenerate all activation preimages by the converse test of opposite.py."""
from hashlib import sha256
import json
from pathlib import Path
import sys
from types import FunctionType

from pair_plan import RULES, DELETE
import opposite


def audit(root,path,rules=RULES,deletions=DELETE):
    # Bind both original functions to the new input. The geometric
    # computations and assertions are unchanged. Discard only the two
    # summaries listing selected rule numbers from the previous trial.
    data = Path(opposite.__file__).read_bytes()
    assert sha256(data).hexdigest()=="b99d7fa2c75b62f26ef7f7c0953ce2d21bec608aec12f6f6e8c1447d6570470c"
    env = dict(vars(opposite),RULES=rules,DELETE=deletions)
    env["ratios"] = FunctionType(opposite.ratios.__code__,env)
    result = FunctionType(opposite.audit.__code__,env)(root,path)
    result.pop("at_four")
    result.pop("at_three")
    assert result["required"]==sum(result["counts"])
    return result


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(audit(Path(sys.argv[1]),Path(sys.argv[2])),indent=2))
