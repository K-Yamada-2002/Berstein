from pathlib import Path
from collections import deque,defaultdict
import json
data=list(map(int,Path('outY/chart').read_text().split()));N,W,D,T,Q=data[:5];rows=[data[5+9*i:5+9*(i+1)]for i in range(N)];partial=data[-N:]
assert N==58 and rows[57][0]<0
a,b=rows[57][3:5];assert rows[34][3]<=Q*Q//(Q+b)<=-(-Q*Q//(Q+a))<=rows[34][4]
rows[57][0]=34
bans=json.load(open('Y.json'))['bans']
word='1321131211231'; P=set(word[:i]for i in range(len(word)))
def tr(s,d):
 v=s+str(d)
 if v.endswith(word):return None
 return max((p for p in P if v.endswith(p)),key=len)
def walk(w):
 s=''
 for d in w:s=tr(s,d);assert s is not None
 return s
def nexts(z):
 i,s=z;es=[]
 for d,t in enumerate(rows[i][:3],1):
  p=tr(s,d)
  es.append(None if t<0 or p is None else (t,p))
 return es+[None if partial[i]<0 else (partial[i],s)]
# Generate all finite configurations from all base states.
todo=deque((i,'')for i in range(N));seen=set(todo);trans={}
while todo:
 z=todo.popleft();es=nexts(z)
 for t in es:
  if t is not None and t not in seen:seen.add(t);todo.append(t)
 trans[z]=es
# Digit edges with arbitrarily long histories (eliminate transient initial states).
v=set(seen)
while True:
 t={w for z in v for w in trans[z][:3] if w in v}
 if t==v:break
 v=t
root=[(1,walk('111111')),(34,walk('1231'))]
assert all(z in seen for z in root)
# Include root finite histories and every zero-digit partial state reachable
# therein, keeping original geometry and all terminal transitions.
v.update(root);todo=deque(v)
while todo:
 z=todo.popleft()
 for t in trans[z]:
  if t is not None and t not in v:v.add(t);todo.append(t)
# Minimize among same physical base and exactly equivalent digit/partial moves.
labels={z:z[0]for z in v}
while True:
 signatures={z:(z[0],tuple(-1 if t is None else labels[t]for t in trans[z]))for z in v}
 ids={s:i for i,s in enumerate(sorted(set(signatures.values())))}
 new={z:ids[s]for z,s in signatures.items()}
 if len(set(new.values()))==len(set(labels.values())):break
 labels=new
groups=defaultdict(list)
for z,i in new.items():groups[i].append(z)
# old base IDs kept for one representative each; additional clones appended.
primary={}
for i in range(N):
 candidates=[k for k,g in groups.items()if g[0][0]==i]
 assert candidates, i
 primary[i]=min(candidates,key=lambda k: min((len(z[1]),z[1])for z in groups[k]))
ids={k:i for i,k in primary.items()}
for k in sorted(set(groups)-set(ids)):ids[k]=len(ids)
out=[]
for k,cls in sorted(groups.items(),key=lambda x:ids[x[0]]):
 i0,s=cls[0];es=[-1 if t is None else ids[new[t]]for t in trans[i0,s]]
 out.append(dict(base=i0,contexts=sorted(z[1]for z in cls),edges=es[:3],partial=es[3]))
def accept(w):
 s=set(range(len(out)))
 for d in map(int,w):s={out[z]['edges'][d-1]for z in s if out[z]['edges'][d-1]>=0}
 return bool(s)
assert all(not accept(w)for w in bans)
# strengthen language comparison: product every Y58 source state path against
# N68 full state subsets; old finite word language must be included.
old=[r[:3]for r in rows];old[57]=[-1,37,33]
A=(2**N-1,2**len(out)-1);todo=deque([A]);visited={A}
def step(g,m,d):
 z=0
 while m:
  i=(m&-m).bit_length()-1;m^=1<<i;j=g[i][d]
  if j>=0:z|=1<<j
 return z
while todo:
 a,b=todo.popleft()
 for d in range(3):
  aa=step(old,a,d);bb=step([z['edges']for z in out],b,d)
  if not aa:continue
  assert bb
  z=aa,bb
  if z not in visited:visited.add(z);todo.append(z)
print(json.dumps(dict(base=N,raw_product=len(seen),actual_histories=len(v),minimal=len(out),root=[ids[new[z]]for z in root],old_language_product_states=len(visited),strict_witness='131211231',bad=[],clones={i:sum(z['base']==i for z in out)for i in range(N)if sum(z['base']==i for z in out)>1}),indent=2))
assert accept('131211231')
Path('conditional31-v2.json').write_text(json.dumps(out,indent=2))
# Materialize new chart, preserving the original physical shape/envelope
# coordinate of each cloned base state, only replacing transition targets.
n=len(out);dest=Path('out70');dest.mkdir(exist_ok=True)
mp=json.load(open('outY/state-map.json'));basegeometry=Path('outY/geometry.mask').read_text().split()[1:]
geo=[];newrows=[];newpart=[]
for z in out:
 b=z['base'];newrows.append(z['edges']+rows[b][3:]);newpart.append(z['partial']);geo.append(basegeometry[b])
for i,row in enumerate(newrows):
 for d,t in enumerate(row[:3],1):
  if t<0:continue
  a,b=row[3:5];lo=Q*Q//(d*Q+b);hi=-(-Q*Q//(d*Q+a))
  assert newrows[t][3]<=lo<=hi<=newrows[t][4]
 t=newpart[i]
 if t>=0:
  assert newrows[t][3]<=row[3]<=row[4]<=newrows[t][4] and newrows[t][0]==-1
  assert newrows[t][1:3]==row[1:3]
cut=data[5+9*N:-N]
with (dest/'chart').open('w')as f:
 print(n,W,D,T,Q,file=f)
 for r in newrows:print(*r,file=f)
 print(*cut,file=f);print(*newpart,file=f)
(dest/'geometry.mask').write_text(f'{n}\n'+'\n'.join(geo)+'\n')
mp['states']=[mp['states'][z['base']]for z in out]
(dest/'state-map.json').write_text(json.dumps(mp,indent=2))
rr=json.load(open('outY/root-bindings.json'))[0];g,k=divmod(rr['row'],W);rr['row']=(2*(ids[new[root[0]]]*n+ids[new[root[1]]])+g%2)*W+k
(dest/'root-bindings.json').write_text(json.dumps([rr],indent=2))
