"""Independent exact transcript binding for all re-emitted phase 4/5
arrivals, all successful local jobs and every fired duty. This checks
context/identity, not the completeness of the inverse-parent cover."""
from pathlib import Path
from collections import defaultdict,Counter
from hashlib import sha256
import json
root=Path(__file__).resolve().parent.parent
Q=2**40;D=208;W=419;N=42;T=64
chart=root/'rank127/state/chart';rows=root/'rank127/state/rows';first=root/'restored/data19/first19.txt';flagpath=root/'rank127/run/full-flags.txt'
ls=chart.read_text().splitlines();assert tuple(map(int,ls[0].split()))==(N,W,D,T,Q)
adj=[list(map(int,l.split()))[:3]for l in ls[1:N+1]]
cuts=list(map(int,ls[N+1].split()));assert len(cuts)==W*T+1
restr=[tuple(map(int,l.split()))for l in ls[N+2:]]
assert all(len(a)==N for a in restr)
def walk(i,w):
 for d in w:
  i=adj[i][int(d)-1]
  if i<0:return -1
 return i
def legal(i,w,j):
 k=walk(i,w);return k>=0 and (k==j or any(a[k]==j for a in restr))
flags=defaultdict(list)
with flagpath.open()as f:
 active=list(map(int,next(f).split()))
 for l in f:
  i,z,side,s,o,w=l.split();i,z,side,s,o=map(int,(i,z,side,s,o));flags[i,z].append((side,s,o,''if w=='-'else w))
assert sum(map(len,flags.values()))==106158
def digest(p):
 with open(p,'rb') as f:return __import__('hashlib').file_digest(f,'sha256').hexdigest()
parents=set();childqueries=defaultdict(set);contexts={};result=[]
for phase,parts,limit,cutoff,expected,expectedjobs in [(4,16,12,5,13909,4177),(5,32,14,4,7922,6067)]:
 name=root/'work19'/f'phase{phase}';a=Path(str(name)+'.arrivals').read_text().splitlines();c=Path(str(name)+'.context').read_text().splitlines();j=Path(str(name)+'.jobs').read_text().splitlines()
 assert len(a)==len(c)==expected and len(j)==expectedjobs
 jobs={}
 for l in j:
  a0=l.split();ns=list(map(int,a0[:13]));ord,id,z,rank,xa,xb,ya,yb,sa,sb,lo,hi,n=ns
  assert len(a0)==13+2*n and ord not in jobs
  duties=Counter((int(a0[13+2*i]),a0[14+2*i])for i in range(n))
  jobs[ord]=(ns,duties)
  childqueries[id].add(z)
 assert len(jobs)==expectedjobs
 rr=[]
 for ord,(l,c0) in enumerate(zip(a,c),1):
  t=l.split();assert len(t)==40
  n=list(map(int,t[:38]));wx=''if t[38]=='-'else t[38];wy=''if t[39]=='-'else t[39]
  o,i,j,sg,rank,ka,kb,S=map(int,c0.split())
  assert o==ord and S==parts and (i,j)==(n[26],n[28]) and sg in (0,1) and 0<rank<=20
  assert -W*T<=ka<kb<=0 and (ka//T)==((kb-1)//T)
  assert cuts[W*T+ka]==n[7] and cuts[W*T+kb]==n[8]
  assert legal(i,wx,n[27]) and legal(j,wy,n[29])
  parity=(sg+len(wx)+len(wy))%2;sw=n[24];flip=(len(wx)%2)^(sw and parity)
  assert flip==n[25]
  parent=((i*N+j)*2+sg)*W+(ka//T+W)
  parents.add((rank,parent));rr.append((rank,parent,n[5],n[6]))
  if ord not in jobs:continue
  x,duties=jobs[ord];a2,b2=(n[29],n[27])if sw else (n[27],n[29])
  child=((a2*N+b2)*2+parity)*W+(n[21]+W)
  z=207-n[0]if flip else n[0]
  assert x[:3]==[ord,child,z] and x[4:8]==n[34:38] and x[8:10]==n[22:24] and x[10:12]==n[3:5]
  actual=Counter()
  for side,s,o,w in flags[child,z]:
   parentSide=side^sw
   src,word=(j,wy)if parentSide else(i,wx)
   if s==0 or (0<s<len(word) and word[-s:]==w[:s] and walk(src,word[:-s])==o):
    assert w and s<len(w)
    actual[side,w[s:]]+=1
  assert actual==duties,(phase,ord,child,z,actual,duties)
 contexts[phase]=(rr,jobs)
 result.append(dict(phase=phase,parts=parts,arrivals=expected,jobs=expectedjobs,full_fired_duties=sum(sum(v[1].values())for v in jobs.values())))
# Independently extract exactly the required first bands and the rank
# of every selected child atom. Nonmonitored parents use rank20 and
# ordinary table membership. No arbitrary pointwise rank rounding.
pranks={};cranks={};nrecords=0
with first.open()as f:
 for l in f:
  r,id,*runs=map(int,l.split());nrecords+=1
  if (r,id) in parents:pranks[r,id]=list(zip(runs[::2],runs[1::2]))
  if id in childqueries:
   for z in childqueries[id]:
    if any(a<=z<b for a,b in zip(runs[::2],runs[1::2])):
     assert (id,z)not in cranks;cranks[id,z]=r
assert nrecords==5945479
baseids={id for r,id in parents if r==20}|set(childqueries);base={}
with rows.open()as f:
 for id,l in enumerate(f):
  if id in baseids:
   run=list(map(int,l.split()));base[id]=list(zip(run[::2],run[1::2]))
assert len(base)==len(baseids)
for phase,(rr,jobs)in contexts.items():
 for rank,id,l,h in rr:
  a=base[id]if rank==20 else pranks[rank,id]
  assert l<=h and any(x*Q<=l<=y*Q for x,y in a)and any(x*Q<=h<=y*Q for x,y in a),(phase,rank,id,l,h,a)
 for ns,_ in jobs.values():
  _,id,z,rank=ns[:4]
  assert any(a<=z<b for a,b in base[id]) and cranks.get((id,z),19)==rank
out=dict(status='pass exact input/context/duty identities and parent/child ranks only; no cover assertion',unique_parent_rank_rows=len(parents),child_cells=sum(map(len,childqueries.values())),first_records=nrecords,phases=result,pins={p.name:digest(p)for p in [chart,rows,first,flagpath]})
(root/'work19/context-audit.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)
