"""Check the numerical margins only. Uses the earlier certified input bounds."""
from fractions import Fraction as F
from pathlib import Path
import json

RATES = Path(__file__).resolve().parents[1]/"2026-12-29-loss"/"rates.json"
BOUNDS = (
    ("41/10",".24449384479379",".24449384479380","4.32442099","4.32443090"),
    ("43/10",".316859440881258",".316859440881259","3.30841775","3.30843392"),
)


def checks():
    data = json.loads(RATES.read_bytes())
    e = F(1,1000)
    c = 1-e/8
    out = {}
    for q,d0,d1,a0,a1 in BOUNDS:
        # The lower-rate test uses the larger value of the exponent.
        s0 = F(data[q]["upper"]["s"])
        s1 = F(data[q]["lower"]["s"])
        dl,dh = F(d0),F(d1)
        al,ah = 2*s0/dh-1,2*s1/dl-1
        assert F(1,5)<dl<dh<2*s0/3<2*s1/3<F(2,3)
        assert F(a0)<al<ah<F(a1)
        # log2(3)<2. m=2 ceil(e L)+3, so 3^m=O(2^(4e L)).
        saving = [(1-c)*dl, (1-e)*dl-4*e, e*(6*s0-7*dh)/8]
        assert min(saving)>F(1,40000)
        # Slack in the minimum arm length compared with the added ends.
        assert c/4>2*e and c/4>F(1,5)
        out[q] = dict(s=[str(s0),str(s1)],delta=[d0,d1],alpha=[a0,a1],
                      exponent_margins=list(map(str,saving)))
    return out


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(checks(),indent=2))
