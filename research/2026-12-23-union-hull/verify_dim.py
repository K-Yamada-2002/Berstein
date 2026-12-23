"""Independent exact polynomial sign checks for newly constructed hulls."""
from pathlib import Path
from fractions import Fraction as F
import json,sys
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent/'2026-12-23-transfer-independent'))
from dim import verify
data=json.loads((D/'hull.json').read_text())
out={}
for name,start,stop in [('mix1317','0.65069915410','0.65069915412'),
                        ('mix13cp35','0.65074686195','0.65074686197')]:
    b=data[name]['safe']['bans']
    vec=[list(map(int,l.split())) for l in (D/(name+'.poly')).read_text().splitlines()]
    lo,hi=F(start),F(stop)
    out[name]=dict(lower=str(lo),upper=str(hi),lower_margin_times_10_22=verify(b,vec,lo,True),
        upper_margin_times_10_22=verify(b,vec,hi,False))
print(json.dumps(out,indent=2))
