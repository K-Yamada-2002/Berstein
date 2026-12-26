"""Targeted source-specific restriction clones for the troublesome partial menus."""
from pathlib import Path
from fractions import Fraction as F
import json,sys
p=Path(__file__).resolve().parents[1]/'repo/research/2026-12-20-width';sys.path.insert(0,str(p))
from chart import Chart,digits,shape_image,UNIT
from verify import Binding
def create(name,mode):
 src=json.load(open('cap430/roots.json'));cfg=json.load(open(src['source']));W,D=src['W'],src['D']
 old=Chart(tuple(cfg['bans']),W,D,'2.42',memory=1,group='23+12')
 if mode=='12only':
  c=Chart(tuple(cfg['bans']),W,D,'2.42',memory=1,group='12')
  # Exact mapping of ordinary states by representative; all other omitted
  # restriction states genuinely absent.
  projection=[old.index[old.key(w)]for w in c.reps]
  for k in range(len(c.reps),c.n):
   x=[i for i,t in enumerate(c.partial)if t==k]
   q={old.second[projection[i]]for i in x};assert len(q)==1 and min(q)>=0
   projection.append(q.pop())
 else:
  c=old
  projection=list(range(c.n));rows=[c.partial,c.second]
  # All first-three troublesome states are the 23 menu. Their raw obstruction
  # counts exceed 450 each; selected 12 menu is also split.
  splitset={36,37,41,49,39}
  if mode=='cloneall':splitset={x for row in rows for x in row if x>=0}
  split=[]
  for menu in rows:
   groups={k:[i for i,t in enumerate(menu)if t==k]for k in splitset if k in menu}
   for k,ss in groups.items():
    c.shapes[k]=c.shapes[ss[0]]
    children=[]
    for i in ss[1:]:
     new=c.n;c.n+=1;projection.append(k)
     c.edges.append(c.edges[k]);c.ends.append(c.ends[k]);c.shapes.append(c.shapes[i])
     for v in rows:v.append(-1)
     menu[i]=new;children.append(new)
    split.append({'old':k,'sources':ss,'clones':[k]+children})
  print('split',split,flush=True)
  assert len(c.edges)==len(c.ends)==len(c.shapes)==len(c.partial)==len(c.second)==c.n
  for row in rows:
   for i,k in enumerate(row):
    if k<0:continue
    assert c.shapes[k][0]<=c.shapes[i][0]<c.shapes[i][1]<=c.shapes[k][1]
    assert all((b<0 or a==b)for a,b in zip(c.edges[i],c.edges[k]))
  for i,row in enumerate(c.edges):
   for d,j in enumerate(row,1):
    if j>=0:
     l,h=shape_image(c.shapes[i],d);assert c.shapes[j][0]<=l<=h<=c.shapes[j][1]
 out=Path(name);out.mkdir(exist_ok=True);c.write(out/'chart',64)
 (out/'geometry').write_text(f'{c.n}\n'+''.join(''.join('1'if j>=0 else '0'for j in row)+'\n'for row in c.edges))
 with (out/'rows').open('w')as f:f.write((f'0 {D}\n')*(2*c.n*c.n*W))
 table=[f'0 {D}']*(2*c.n*c.n*W);b=Binding(c,table);R=[]
 for root in src['roots']:
  w,v=root['pair'];a=root['atom'];x,y=b.side(w),b.side(v)
  if x[4][0]<y[4][0]:x,y=y,x
  lo,hi=x[4],y[4]
  from bisect import bisect_right
  k=bisect_right(b.cuts,UNIT*(hi[0]/lo[1]))-1
  row=(2*(x[0]*c.n+y[0])+(x[1]^y[1]))*W+k
  table[row]=f'{a} {a+1}'
  l,h,r=next(b.bands(w,v));table[row]=f'0 {D}'
  assert r['cell']==row and r['guaranteed']==root['guaranteed']
  q=dict(root);q['row']=row;R.append(q)
 (out/'roots.json').write_text(json.dumps({**src,'chart_states':c.n,'roots':R,'projection':projection,'mode':mode},indent=2)+'\n')
 (out/'projection.json').write_text(json.dumps({'old_N':len(old.edges)if mode=='12only'else 59,'new_N':c.n,'map':projection,'mode':mode},indent=2)+'\n')
 print(name,c.n,'root0',R[0],flush=True)
if __name__=='__main__':create(sys.argv[1],sys.argv[2])
