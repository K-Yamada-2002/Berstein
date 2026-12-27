import sys,json
from pathlib import Path
from fractions import Fraction as F
src=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(src/'2026-12-20-width'))
from chart import Chart,digits
from verify import Binding
cfg=json.load(open(src/'2026-12-26-hazel-union-r11/union.json'))
c=Chart(tuple(cfg['bans']),160,2048,'2.42',memory=1,group='23',split=())
c.write(Path('fine-chart'),64)
class Dummy:
 def __len__(self):return 2*c.n*c.n*160
 def __getitem__(self,k):return '385 386'
b=Binding(c,Dummy())
ll,hh,data=next(b.bands('112212','12111211'))
assert data['cell']==29854
print(json.dumps(data,indent=2))
