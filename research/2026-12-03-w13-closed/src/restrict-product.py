"""Keep the original coordinates/anchor intervals. Restrict the sequence of legal moves."""
from pathlib import Path
from itertools import product
from collections import defaultdict
from hashlib import sha256
import numpy as np
import json,sys
src,dst,seed,output,mode,*extra=sys.argv[1:]
assert mode in ('static','split') and all(w==w[::-1] or w[::-1] in extra for w in extra)
raw=Path(src+'.dat').read_text().splitlines();m=json.loads(Path(src+'.json').read_text())
h=raw[0].split();n,e,L,H,T,P=map(int,h[1:7]);words=m['ext'];keys=[tuple(k)for k in m['geometry']];orig=m['forbidden']
assert len(keys)==n and len(words)==e and len(set(keys))==n
def prefixset(B):return {w[:j]for w in B for j in range(len(w))}
cc,qq=prefixset(orig),prefixset(extra)
def ctx(w,S):return max((p for p in S if w.endswith(p)),key=len)
def legal(w,bans):return all(q not in w for q in bans)
lastlen=len(keys[0][2]);maxlen=max(max(map(len,cc)),max(map(len,qq)),lastlen)
idx={k:i for i,k in enumerate(keys)}
qs=defaultdict(set)
# Reachability in the exact product suffix automaton avoids enumerating
# all words of length maxlen, including for long sharp blockers.
stack=[('',0,'',''),('',1,'','')];seen=set(stack)
while stack:
 a,parity,last,q=stack.pop()
 old=(a,parity,last)
 if old in idx:qs[idx[old]].add(q)
 for d in '123':
  if not legal(a+d,orig) or not legal(q+d,extra):continue
  x=(ctx(a+d,cc),1-parity,(last+d)[-lastlen:],ctx(q+d,qq))
  if x not in seen:seen.add(x);stack.append(x)
pos=1+T+P+H-L+2;prefix=raw[1:pos];blocks=[]
for i in range(n):
 z=int(raw[pos+1].split()[-1]); of=pos+2+z; blocks.append((raw[pos:of],raw[of:of+e]));pos=of+e
assert pos==len(raw)
part=sorted((i,z)for i in range(n)for z in qs[i]) if mode=='split' else [(i,'')for i in range(n)]
ni={p:j for j,p in enumerate(part)}
drops=0; kept=0; fail_safe=0; out=[]
for ix,(i,q) in enumerate(part):
 pre,edges=blocks[i]
 X=([q] if mode=='split' else sorted(qs[i]))
 out.extend(pre)
 for j,row in enumerate(edges):
  if j==0:
   z=row.split();assert int(z[0])==i;z[0]=str(ix);out.append(' '.join(z));continue
  if row=='-1':out.append(row);continue
  a=row.split(); to=int(a[0]);w=words[j]
  safe=bool(X) and all(legal(z+w,extra) for z in X)
  dest=ctx(q+w,qq) if mode=='split' else ''
  if safe and (to,dest) not in ni:fail_safe+=1;safe=False
  if not safe:drops+=1;out.append('-1')
  else:
   a[0]=str(ni[to,dest]);out.append(' '.join(a));kept+=1
h[1]=str(len(part));Path(dst+'.dat').write_text('\n'.join([' '.join(h)]+prefix+out)+'\n')
D=np.fromfile(seed,dtype=np.uint8).reshape(n,n,H-L+1,T)
I=np.array([i for i,q in part]);D[I[:,None],I[None,:]].tofile(output)
m['root']=[];m['additional_bans']=extra;m['copied_base_states']=part;m['base_geometry']=keys;m['base_graph_sha256']=sha256(Path(src+'.dat').read_bytes()).hexdigest()
m['geometry']=[keys[i] for i,q in part]
m['filter_mode']=mode
Path(dst+'.json').write_text(json.dumps(m,indent=2)+'\n')
print(json.dumps(dict(mode=mode,old_states=n,states=len(part),extra_bans=extra,kept=kept,dropped=drops,
   destination_suppressed=fail_safe,ambiguous=sum(len(q)>1 for q in qs.values()),sizes={str(i):sum(len(q)==i for q in qs.values())for i in range(1,8)})))
