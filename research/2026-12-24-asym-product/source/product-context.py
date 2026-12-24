"""Old geometry with a minimal hazard-history quotient, for an asymmetric pair.
The copied old table is a discovery candidate, not an accepted new table."""
import sys,json,lzma,hashlib
from pathlib import Path
from collections import deque
from fractions import Fraction as F
R=Path(sys.argv[1]).resolve();W=R/'research/2026-12-20-width';out=Path(sys.argv[2]);out.mkdir(exist_ok=False);FINE=int(sys.argv[3]);B=set(sys.argv[4:]);assert len(B)==2 and B=={v[::-1]for v in B}
sys.path.insert(0,str(W));from chart import Chart,digits,UNIT,ratio_cuts
cfg=json.load(open(W/'hazel.json'));c=Chart(tuple(cfg['bans']),cfg['width'],cfg['grid'],cfg['scale'],memory=cfg.get('memory',2),split=tuple(cfg['split']),group=cfg['group'])
pre={''}|{v[:i]for v in B for i in range(1,len(v))}
def step(p,d):
 w=p+d
 if any(w.endswith(v)for v in B):return None
 return max((v for v in pre if w.endswith(v)),key=len)
def scan(w):
 p=''
 for d in w:p=step(p,d);assert p is not None
 return p
roots=[(c.index[c.key(digits(w))],scan(w))for w in ('111111','1231')]
seen=set(roots);todo=list(roots);E={}
for i,p in todo:
 es=[]
 for d,j in zip('123',c.edges[i]):
  q=step(p,d) if j>=0 else None
  es.append(None if q is None else (j,q))
 es.append(None if c.partial[i]<0 or any(z is None for z in es) else (c.partial[i],p))
 E[i,p]=es
 for z in es:
  if z is not None and z not in seen:seen.add(z);todo.append(z)
# Deterministic congruence, never combine unequal old chart geometry.
labels={z:z[0]for z in sorted(seen)}
while True:
 lookup={};new={}
 for z in sorted(seen):
  sig=(z[0],*(labels.get(t,-1)for t in E[z]))
  new[z]=lookup.setdefault(sig,len(lookup))
 if all((labels[a]==labels[b])==(new[a]==new[b])for a in seen for b in seen):
  labels=new;break
 labels=new
N=len(set(labels.values()));assert N<=100
groups=[[]for _ in range(N)]
for z in sorted(seen):groups[labels[z]].append(z)
st=[]
for g in groups:
 z=g[0];i=z[0];e=[labels.get(t,-1)for t in E[z]]
 assert all(t[0]==i and [labels.get(v,-1)for v in E[t]]==e for t in g)
 st.append((i,e))
D=c.grid*FINE;W0=c.width;T=cfg['ratio_parts'];cuts=ratio_cuts(W0,T,c.scale)
with (out/'chart').open('w')as f:
 print(N,W0,D,T,UNIT,file=f)
 for i,e in st:print(*e[:3],*c.shapes[i],*c.ends[i],file=f)
 print(*cuts,file=f);print(*(e[3]for i,e in st),file=f)
(out/'geometry.mask').write_text(str(N)+'\n'+'\n'.join(''.join('1' if x>=0 else '0'for x in c.edges[i])for i,e in st)+'\n')
# Support mask uses the same old shape interval, but records which cells
# can be reached after K appended digits or from either physical root
# before K digits. Zero-digit restrictions keep geometry exactly.
S=16;K=6;support=[[False]*S for _ in st]
box=[(F(c.shapes[i][0],UNIT),F(c.shapes[i][1],UNIT))for i,e in st]
def image(a,d):return 1/(d+a[1]),1/(d+a[0])
def mark(i,z):
 a,b=box[i];assert a<=z[0]<=z[1]<=b
 for j in range(S):
  l=F(c.shapes[st[i][0]][0]+(c.shapes[st[i][0]][1]-c.shapes[st[i][0]][0])*j//S,UNIT)
  h=F(c.shapes[st[i][0]][0]+(c.shapes[st[i][0]][1]-c.shapes[st[i][0]][0])*(j+1)//S,UNIT)
  if l<=z[1] and z[0]<=h:support[i][j]=True
def path(i,z,k):
 if not k:
  mark(i,z)
  if st[i][1][3]>=0:mark(st[i][1][3],z)
  return 1
 return sum(path(t,image(z,d),k-1)for d,t in enumerate(st[i][1][:3],1)if t>=0)
pcounts=sum(path(i,box[i],K)for i in range(N))
def shape(w):
 q=F(0)
 for d in w:q=1/(int(d)+q)
 return q,q
rootsnew=[labels[z]for z in roots]
for w,i in zip(('111111','1231'),rootsnew):
 for k in range(K):path(i,shape(w),k)
assert all(any(x)for x in support)
(out/'shape.mask').write_text(f'{N} {S}\n'+'\n'.join(''.join('1'if q else'0'for q in s)for s in support)+'\n')
raw=(W/'hazel.txt.xz').read_bytes();assert hashlib.sha256(raw).hexdigest()==cfg['sha256']
old=lzma.decompress(raw).splitlines();assert len(old)==2*c.n*c.n*W0
def scale(w):
 if not w:return b'\n'
 return (' '.join(str(FINE*int(x))for x in w.split())+'\n').encode()
scaled=[scale(w)for w in old]
with (out/'rows').open('wb')as g:
 for i,e in st:
  for j,t in st:
   a=2*(i*c.n+j)*W0;g.writelines(scaled[a:a+2*W0])
# Old ratio bin -26, both even, sign=0; use the original physical envelope root.
root=(2*(rootsnew[0]*N+rootsnew[1])+1)*W0-26
oldroot=(2*(roots[0][0]*c.n+roots[1][0])+1)*W0-26
assert oldroot==62405
r=dict(bans=sorted(B),fine=FINE,ordinary_old=c.n,states=N,raw_states=len(seen),groups=groups,old_geom=[i for i,e in st],edges=[e for i,e in st],roots=rootsnew,row=root,old_row=oldroot,support=sum(sum(x)for x in support),paths=pcounts)
(out/'map.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps({k:v for k,v in r.items()if k not in ('groups','edges','old_geom')}))
