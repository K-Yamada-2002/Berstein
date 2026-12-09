from pathlib import Path
from math import isqrt
import itertools,json
Y=1<<44;S=10**12;up=lambda a,b:-(-a//b)
def upperQ(c,b,l,k):return isqrt(S*S*Y**k//((c*l+b*Y)**k))+1
for n in range(1,7):
 k=0
 for w in itertools.product((1,2,3),repeat=n):
  c,d=0,1
  for x in w:c,d=d,c+x*d
  k+=upperQ(c,d,Y//4,3)
 if k<S:
  print(json.dumps(dict(full_ternary=True,block=n,upper_weight=k,scale=S)),flush=True);break
else:raise RuntimeError('full upper bound did not pass')
for p in sorted(Path('combined').glob('*.json')):
 known={tuple(map(tuple,g))for g,*_ in json.loads((Path('half-certs')/p.name).read_text())}
 known|={tuple(map(tuple,g))for g,*_ in json.loads((Path('block-half-certs')/p.name).read_text())}
 d=json.loads(p.read_text());records=[]
 for z in d['certified']:
  E=z['graph']
  if tuple(map(tuple,E))not in known:continue
  G={i:[]for i,_,_ in E}
  for i,a,j in E:G[i].append((a,j))
  B={i:(Y//4,up(4*Y,5))for i in G}
  for _ in range(10):
   B={i:(min(Y*Y//(a*Y+B[j][1])for a,j in e),max(up(Y*Y,a*Y+B[j][0])for a,j in e))for i,e in G.items()}
  M={i:[(i,0,1)]for i in G}
  def trial(A):
   v={i:S for i in G}
   for k in range(1,15):
    v={i:up(sum(w*v[j]for j,w in e.items()),S)for i,e in A.items()}
    if max(v.values())<S:return k
  for k in range(1,5):
   M={i:[(j,g,c+a*g)for q,c,g in e for a,j in G[q]]for i,e in M.items()}
   A={i:{}for i in G}
   for i,e in M.items():
    for j,c,b in e:A[i][j]=A[i].get(j,0)+upperQ(c,b,B[j][0],1)
   n=trial(A)
   if n:records.append([E,k,n]);break
 (Path('quarter-certs')/p.name).write_text(json.dumps(records,separators=(',',':'))+'\n')
 print(json.dumps(dict(file=p.name,checked=len(known),pass_count=len(records))),flush=True)
