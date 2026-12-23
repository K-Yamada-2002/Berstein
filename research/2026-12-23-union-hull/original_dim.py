"""Second exact verification using the existing project's operator checker."""
from pathlib import Path
from fractions import Fraction as F
import json,sys,os
D=Path(__file__).resolve().parent
R=Path(os.environ.get("BERSTEIN_ROOT",D.parents[1]))
sys.path.insert(0,str(R/'research/2026-12-20-levels'))
from levels import graph,verify
data=json.loads((D/'hull.json').read_text())
out={}
for n,l,h in [('mix1317','0.65069915410','0.65069915412'),('mix13cp35','0.65074686195','0.65074686197')]:
 e,_=graph(data[n]['safe']['bans']);v=[list(map(int,l.split())) for l in (D/(n+'.poly')).read_text().splitlines()]
 out[n]=dict(lower=verify(e,v,F(l),True),upper=verify(e,v,F(h),False))
print(json.dumps(out,indent=2))
