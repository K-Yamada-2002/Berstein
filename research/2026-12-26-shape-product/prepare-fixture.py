"""Regenerate exact chart and physical entry from existing main sources."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import sys,json
d=Path(__file__).resolve().parent;w=Path(sys.argv[1]);w.mkdir(parents=True,exist_ok=True)
p=d.parent/'2026-12-20-width';sys.path.insert(0,str(p))
from chart import Chart,digits,UNIT
from verify import Binding
cfg=json.load(open(p/'hazel.json'))
c=Chart(tuple(cfg['bans']+['21123','31123']),419,208,cfg['scale'],
        split=tuple(cfg['split']),memory=cfg.get('memory',2),group='23')
c.write(w/'chart',64)
(w/'geometry').write_text(f'{c.n}\n'+''.join(''.join('1'if j>=0 else '0' for j in row)+'\n' for row in c.edges))
R=2*c.n*c.n*c.width
(w/'rows').write_text(f'0 {c.grid}\n'*R)
(w/'empty.rows').write_text('\n'*R)
class Dummy:
    def __len__(self):return R
    def __getitem__(self,k):return '81 82'
b=Binding(c,Dummy());x,y=b.side('111111'),b.side('1231')
arms=[('111111',x),('1231',y)]
if x[4][0]<y[4][0]:arms.reverse()
q=[]
for word,side in arms:
    value=F(0)
    for a in word:value=1/(int(a)+value)
    q.append([side[0],value])
lo,hi,root=next(b.bands('111111','1231'))
assert root['cell']==26371 and root['run']==[81,82]
for (word,side),(i,r) in zip(arms,q):
    assert i==side[0]
    assert F(c.shapes[i][0],UNIT)<=r<=F(c.shapes[i][1],UNIT)
i,value=q[0];l,h=c.shapes[i];assert F(l+(h-l)*2//4,UNIT)<=value<=F(l+(h-l)*3//4,UNIT)
(w/'seeds').write_text(''.join(f'{i} {v.numerator} {v.denominator}\n' for i,v in q))
out=dict(states=c.n,rows=R,chart_sha=sha256((w/'chart').read_bytes()).hexdigest(),
         geometry_sha=sha256((w/'geometry').read_bytes()).hexdigest(),row=root['cell'],atom=81,
         wide_shape=str(q[0][1]),narrow_shape=str(q[1][1]),wide_cell=2,
         lower=str(lo),upper=str(hi),guaranteed=root['guaranteed'])
assert out['chart_sha']=='49d7f76c85dcd61ff60abf624e15d5530f03e9852cc941fbc8f34acf36f3503d'
assert out['geometry_sha']=='d83b143ea737ba64c6d87f7c5e16e5414eefa97f54ae48e92872e3b5553cb057'
print(json.dumps(out,indent=2))
