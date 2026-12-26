"""Independent mixed-arm graph guard and cross-only width chart."""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict,deque
from bisect import bisect_right
from math import isqrt
import sys,json
p=Path(__file__).resolve().parents[1]/'2026-12-20-width'
sys.path.insert(0,str(p))
from chart import Chart,digits,ratio_cuts,UNIT
from verify import Binding
cfg=json.load(open(p/'hazel.json'))
root=('111111','1231')
extra=[['3211'],['21123','31123']]
def chart(bans):return Chart(tuple(cfg['bans']+bans),cfg['width'],cfg['grid'],cfg['scale'],split=tuple(cfg['split']),memory=cfg.get('memory',2),group='23')
cs=[chart(b)for b in extra]
def matrix(w):
 a,b,c,d=1,0,0,1
 for x in w:a,b,c,d=b,a+x*b,d,c+x*d
 return a,b,c,d
def interval(w):
 p,q=w;a,b,c,d=matrix((p+q*(1+160//len(q)))[:160]);return tuple(sorted((F(b,d),F(a+b,c+d))))
def guard(order):
 out=defaultdict(list);edges=[];entry=[]
 for k,i in enumerate(order):
  c=cs[i];n=len(c.reps);adj=c.edges[:n];entry.append(c.index[c.key(digits(root[k]))])
  for s,row in enumerate(adj):
   for d,t in enumerate(row,1):
    if t>=0:edges.append((k,s,d,t));out[(k,'R',s)].append((d,(k,'R',t)));out[(k,'L',t)].append((d,(k,'L',s)))
  end=c.index[c.key(digits('222222222222'))];assert adj[end][1]==end
  for s in range(n):
   todo=deque([(s,0)]);seen={s}
   while todo:
    v,n0=todo.popleft()
    if v==end:assert n0<=4;break
    for w in adj[v]:
     if w>=0 and w not in seen:seen.add(w);todo.append((w,n0+1))
   else:raise AssertionError('no pad')
 for a,b in ((0,1),(1,0)):
  w=root[a][::-1]+'3'+root[b];cur=(a,'L',entry[a])
  for k,d in enumerate(w):
   nxt=(b,'R',entry[b]) if k==len(w)-1 else (a,'S',k)
   out[cur].append((int(d),nxt));cur=nxt
 live=set(out)
 while True:
  new={i for i in live if any(j in live for d,j in out[i])}
  if live==new:break
  live=new
 def extreme(start,mx=True):
  state=frozenset([start]);parity=0;seen={};w=[]
  while (state,parity)not in seen:
   seen[state,parity]=len(w);opts=[(d,j)for i in state for d,j in out[i] if j in live];assert opts
   digit=(min if ((parity==0)==mx)else max)(d for d,j in opts)
   state=frozenset(j for d,j in opts if d==digit);w.append(digit);parity^=1
  k=seen[state,parity];return w[:k],w[k:]
 heights=[]
 for k,s,d,t in edges:
  if d==3:
   L,R=extreme((k,'L',s)),extreme((k,'R',t));a,b=interval(L);u,v=interval(R)
   heights.append((3+b+v,3+a+u,k,s,t,L,R))
 heights.sort(reverse=True);hi,lo,k,s,t,L,R=heights[0]
 def prepend(w,p):return list(map(int,p))+w[0],w[1]
 a=interval(prepend(extreme((0,'R',entry[0]),False),'213111111'))
 b=interval(prepend(extreme((1,'R',entry[1]),False),'1'))
 fixed=3+a[1]+b[1];cap=max(hi,fixed)
 return dict(order=order,entry=entry,edges=len(edges),max3edges=len(heights),lower=str(lo),upper=str(cap),approx=float(cap),max_state=[k,s,t],extremizers=[[''.join(map(str,x))for x in z]for z in (L,R)],fixed_upper=str(fixed))
def generate(order,output):
 a,b=[cs[i]for i in order];N=a.n+b.n;W=a.width;D=a.grid;parts=64
 out=Path(output);out.mkdir(exist_ok=True)
 src=[out.parent/['short3211','short21123'][i] for i in order]
 lines=[];extra_lines=[];cuts=None;shapes=[];geometry=[]
 off=0
 for c,sp in zip((a,b),src):
  rows=(sp/'chart').read_text().splitlines();h=list(map(int,rows[0].split()));assert h[:3]==[c.n,W,D]
  for first in rows[1:c.n+1]:
   f=list(map(int,first.split()));lines.append(' '.join(map(str,[i+off if i>=0 else -1 for i in f[:3]]+f[3:])))
  assert cuts is None or cuts==rows[c.n+1];cuts=rows[c.n+1]
  extra_lines.extend(str(int(i)+off if int(i)>=0 else -1)for i in rows[c.n+2].split())
  g=(sp/'geometry').read_text().splitlines();assert int(g[0])==c.n;geometry+=g[1:]
  s=(sp/'shape.mask').read_text().splitlines();assert s[0]==f'{c.n} 16';shapes+=s[1:]
  off+=c.n
 (out/'chart').write_text(f'{N} {W} {D} {parts} {UNIT}\n'+'\n'.join(lines)+'\n'+cuts+'\n'+' '.join(extra_lines)+'\n')
 (out/'geometry').write_text(f'{N}\n'+'\n'.join(geometry)+'\n')
 (out/'shape.mask').write_text(f'{N} 16\n'+'\n'.join(shapes)+'\n')
 class Dummy:
  def __init__(self,n):self.n=n
  def __len__(self):return self.n
 x=Binding(a,Dummy(2*a.n**2*W)).side(root[0]);y=Binding(b,Dummy(2*b.n**2*W)).side(root[1]);y=(y[0]+a.n,*y[1:])
 if x[4][0]<y[4][0]:x,y=y,x
 i,p,m,M,u=x;j,q,A0,A1,t=y
 lo,hi=t[0]/u[1],t[1]/u[0];knots=ratio_cuts(W,1,a.scale);k=bisect_right(knots,UNIT*lo)-1;assert 0<=k<W and hi<=F(knots[k+1],UNIT)
 row=(2*(i*N+j)+(p^q))*W+k
 bands=[]
 for z in range(D):
  l,h=(D-z-1,D-z) if p else (z,z+1)
  L=3+((D-l)*(m[1]+A0[1])+l*(M[1]+A1[1]))/D
  H=3+((D-h)*(m[0]+A0[0])+h*(M[0]+A1[0]))/D
  if F('4.311667686668')<L<H<F('4.311801590503168319'):
   bands.append(dict(atom=z,lo=str(L),hi=str(H),approx=[float(L),float(H)]))
 with (out/'rows').open('w')as f:
  for i in range(N):
   for j in range(N):
    line='0 208\n' if (i<a.n)!=(j<a.n) else '\n'
    f.write(line*(2*W))
 data=guard(order);data.update(row=row,band=bands,states=N,width=W,grid=D,ratio_bin=k-W)
 (out/'root.json').write_text(json.dumps(data,indent=2)+'\n')
 return data
def prepare_sources(work):
    S,K=16,8
    for c,name in zip(cs,['short3211','short21123']):
        out=work/name;out.mkdir(exist_ok=True)
        c.write(out/'chart',64)
        (out/'geometry').write_text(f'{c.n}\n'+''.join(''.join('1' if j>=0 else '0' for j in row)+'\n' for row in c.edges))
        box=[(F(a,UNIT),F(b,UNIT)) for a,b in c.shapes]
        bins=[[(F(a+(b-a)*j//S,UNIT),F(a+(b-a)*(j+1)//S,UNIT))for j in range(S)]for a,b in c.shapes]
        mark=[[False]*S for _ in c.edges]
        def add(i,r):
            l,h=r;assert box[i][0]<=l<=h<=box[i][1]
            for j,(x,y) in enumerate(bins[i]):
                if max(x,l)<=min(y,h):mark[i][j]=True
            if c.partial[i]>=0:add(c.partial[i],r)
        def visit(i,r,k):
            if not k:add(i,r);return
            l,h=r
            for a,j in enumerate(c.edges[i],1):
                if j>=0:visit(j,(1/(a+h),1/(a+l)),k-1)
        for i in range(c.n):visit(i,box[i],K)
        for w in root:
            i=c.index[c.key(digits(w))];q=F(0)
            for a in w:q=1/(int(a)+q)
            for k in range(K):visit(i,(q,q),k)
        assert all(any(row)for row in mark)
        (out/'shape.mask').write_text(f'{c.n} {S}\n'+''.join(''.join('1'if a else '0'for a in row)+'\n'for row in mark))
if __name__=='__main__':
    work=Path(sys.argv[1]).resolve();work.mkdir(parents=True,exist_ok=True)
    prepare_sources(work)
    for order,name in [((0,1),'mixedAB'),((1,0),'mixedBA')]:
        print(json.dumps(generate(order,work/name)),flush=True)
