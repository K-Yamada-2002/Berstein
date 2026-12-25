from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import sys,json
R,D,O=map(Path,sys.argv[1:4]);sys.path.insert(0,str(R/'research/2026-12-20-width'))
from chart import Chart
from verify import Binding
cfg=json.loads((D/'cfg.json').read_text());c=Chart(tuple(cfg['bans']),cfg['width'],cfg['grid'],cfg['scale'],memory=cfg['memory'],group=cfg['group'])
assert c.n==cfg['states']==30
c.write(O/'chart',cfg['parts'])
(O/'geometry').write_text(str(c.n)+'\n'+'\n'.join(''.join('1'if q>=0 else'0'for q in e)for e in c.edges)+'\n')
N=c.n;W=c.width;rows=['']*(2*N*N*W)
r=json.loads((D/'root-binding.json').read_text());i=r['row'];a=r['atom'];rows[i]=f'{a} {a+1}'
b=Binding(c,rows);v=list(b.bands(*r['pair']));assert len(v)==1 and v[0][2]['cell']==i and v[0][2]['run']==[a,a+1] and v[0][2]['guaranteed']==r['band']
assert F(r['band'][0])>F('4.2881')
assert [b.side(w)[0]for w in r['pair']]==[10,1]
print(json.dumps(dict(root=r,states=[10,1],chart_sha256=sha256((O/'chart').read_bytes()).hexdigest(),geometry_sha256=sha256((O/'geometry').read_bytes()).hexdigest()),indent=2))
