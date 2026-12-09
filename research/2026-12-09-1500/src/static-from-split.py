"""Contract a directed split language onto a frozen certified geometry without unioning move permissions."""
from hashlib import sha256
from pathlib import Path
import json,sys
a,b,c=map(Path,sys.argv[1:])
def take(name):
 meta=json.loads(name.with_suffix('.json').read_text())
 raw=name.with_suffix('.dat').read_text().splitlines()
 n,e,L,H,T,P=map(int,raw[0].split()[1:7]); pos=1+T+P+H-L+2
 common=raw[1:pos]; Q=[]
 for i in range(n):
  k=pos+2+int(raw[pos+1].split()[-1]);Q.append((raw[pos:k],raw[k:k+e]));pos=k+e
 assert pos==len(raw)
 return raw[0],common,meta,Q
header,A,j,J=take(a);other,B,k,K=take(b)
assert A==B and j['ext']==k['ext'] and j['base_graph_sha256']==k['base_graph_sha256']
assert j['additional_bans']==k['additional_bans'][:-1], 'exactly one appended forbidden word'
M={tuple(v):i for i,v in enumerate(j['copied_base_states'])}
qmax={z[:i]for z in j['additional_bans'] for i in range(len(z))}
P=[M[(i,max((z for z in qmax if q.endswith(z)),key=len))] for i,q in k['copied_base_states']]
S=[[]for _ in J]
for i,p in enumerate(P):S[p].append(i)
out=[]; got=drop=logical=0
for i,(part,es)in enumerate(J):
 out.extend(part)
 for e,old in enumerate(es):
  if e==0 or old=='-1': out.append(old);continue
  child,tag=old.split(' ',1)
  B=[K[s][1][e] for s in S[i]]
  for v in B:
   if v!='-1':
    q,vtag=v.split(' ',1);assert tag==vtag and P[int(q)]==int(child)
  if B and all(v!='-1'for v in B):out.append(old);got+=1
  else:out.append('-1');drop+=1;logical+=int(any(v!='-1'for v in B))
c.with_suffix('.dat').write_text('\n'.join([header]+A+out)+'\n')
j.update(static_outward_added=k['additional_bans'][-1],static_live_classes=S,static_split_sha256=sha256(b.with_suffix('.dat').read_bytes()).hexdigest())
c.with_suffix('.json').write_text(json.dumps(j,indent=2)+'\n')
print(json.dumps(dict(states=len(J),split_states=len(K),kept=got,removed=drop,strictly_conservative=logical,
 empty_states=sum(not s for s in S),map=P)))
