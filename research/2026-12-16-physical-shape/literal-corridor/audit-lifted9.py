"""End-to-end independent audit of the patched nine-round cover."""
import audit_nested
from pathlib import Path
from audit_backjump import *
def main():
 D=json.loads(Path(sys.argv[1]).read_text())
 audit_nested.audit(sys.argv[1])
 L=leaves(D); S=D['scale']; stats=Counter()
 parts={j:[] for j in range(len(L))}
 for p in (s for s in sys.argv[2:] if s!='--partial'):
  A=json.loads(Path(p).read_text())
  assert A['extra']==1
  for j,d,w,z,a,b,R in A['regions']:
   l,r,lo,hi,path=L[j]
   assert (w,z)==(path[-d] if d else (l,r))
   a,b=Q(a,S),Q(b,S)
   assert lo<=a<b<=hi and d>=0
   verifier(w,z,a,b,R,d+1,A['total'],A['trim'],S,stats)
   parts[j].append((a,b))
 misses=[];width=Q(0)
 for j,box in parts.items():
  _,_,lo,hi,_=L[j]
  t=lo
  for a,b in sorted(box):
   if a>t:break
   t=max(t,b)
  if t!=hi:misses.append(j)
  width+=t-lo
 if '--partial' not in sys.argv:
  assert not misses,misses
 print('nine-round base regions',len(L),'uncovered',misses,'certified prefix mass',float(width/(W[1]-W[0])),dict(stats))
if __name__=='__main__':main()
