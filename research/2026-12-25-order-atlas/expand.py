from pathlib import Path
import sys,json
D,O=map(Path,sys.argv[1:3]);cfg=json.loads((D/'cfg.json').read_text());R=2*cfg['states']**2*cfg['width'];rows=['']*R;ids=[]
for l in (D/'projection.txt').read_text().splitlines():
 r,s=l.split('\t');i=int(r);assert 0<=i<R and (not ids or ids[-1]<i)
 v=list(map(int,s.split()));assert len(v)%2==0
 assert all(0<=a<b<=cfg['grid'] and (j==0 or v[j*2-1]<a)for j,(a,b)in enumerate(zip(v[::2],v[1::2])))
 rows[i]=s;ids.append(i)
assert ids==list(map(int,(D/'order-query-ids').read_text().split())) and len(ids)==1975
(O/'projection.rows').write_text('\n'.join(rows)+'\n');(O/'empty.rows').write_text('\n'*R)
