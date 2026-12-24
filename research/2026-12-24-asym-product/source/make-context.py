"""Reachable history contexts for a new rare pair, with the old chart geometry."""
from pathlib import Path
import sys,json,lzma,hashlib
from collections import deque
R=Path(sys.argv[1]).resolve();W=R/'research/2026-12-20-width'
sys.path.insert(0,str(W));from chart import Chart,digits
cfg=json.load(open(W/'hazel.json'));c=Chart(tuple(cfg['bans']),cfg['width'],cfg['grid'],cfg['scale'],memory=cfg.get('memory',2),split=tuple(cfg['split']),group=cfg['group'])
c.write('chart',cfg['ratio_parts']);raw=(W/'hazel.txt.xz').read_bytes();assert hashlib.sha256(raw).hexdigest()==cfg['sha256'];Path('rows').write_bytes(lzma.decompress(raw))
k=int(sys.argv[2]);a='1123'+'1323'*100;b='121123'+'1323'*100
U=a[:k][::-1]+'3'+b[:k+2];B={U,U[::-1]};pre={''}|{v[:i]for v in B for i in range(1,len(v))}
def newstep(p,d):
 w=p+d
 if any(w.endswith(v)for v in B):return None
 return max((v for v in pre if w.endswith(v)),key=len)
def nscan(w):
 q=''
 for d in w:
  q=newstep(q,d);assert q is not None
 return q
roots=[(c.index[c.key(digits(w))],nscan(w))for w in ('111111','1231')]
seen=set(roots);todo=deque(roots);edges=0
while todo:
 i,p=todo.popleft()
 for d,j in zip('123',c.edges[i]):
  if j<0:continue
  q=newstep(p,d)
  if q is None:continue
  edges+=1
  if (j,q)not in seen:seen.add((j,q));todo.append((j,q))
 if c.partial[i]>=0:
  j=c.partial[i];edges+=1
  if (j,p)not in seen:seen.add((j,p));todo.append((j,p))
contexts=[sorted(p for j,p in seen if j==i)for i in range(c.n)]
assert all(contexts)
with open(f'contexts-{k}.txt','w')as f:
 f.write(f'{len(B)}\n'+'\n'.join(sorted(B))+'\n')
 f.write(str(c.n)+'\n')
 for ps in contexts:f.write(str(len(ps))+' '+' '.join(p or '-' for p in ps)+'\n')
out=dict(k=k,bans=sorted(B),states=c.n,context_pairs=len(seen),edges=edges,roots=roots,contexts=contexts)
Path(f'contexts-{k}.json').write_text(json.dumps(out,indent=2)+'\n')
print(k,B,c.n,len(seen),edges,'max history contexts',max(map(len,contexts)))
