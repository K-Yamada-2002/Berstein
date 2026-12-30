"""Find exact branch-local exclusions inside finite lookahead deficits."""
import json
import sys
from pathlib import Path
from corridor import *
from fractions import Fraction as Q
from verify_cert import bound,legal

def deficit(X):
 for j,(w,z,a,b,rows) in enumerate(X['leaves']):
  for A,B in union([(p[0],p[1]) for p in rows],a,b):
   yield (B-A,j,w,z,A,B)

def prune(w,z,A,B,depth,cap):
 a,b=Q(A,S),Q(B,S)
 todo=[(w,z)];out=[];steps=0
 while todo:
  l,r=todo.pop();steps+=1
  if steps>cap:return None
  lows=[bound(i,0)[0] for i in (l,r)]
  highs=[bound(i,1)[1] for i in (l,r)]
  if 3+sum(highs)<a or b<3+sum(lows):
   out.append((l,r))
   continue
  dl,dr=len(l)-len(w),len(r)-len(z)
  if dl>=depth and dr>=depth:return None
  i=(dr==depth or (dl<depth and highs[0]-lows[0]>=highs[1]-lows[1]))
  kids=[(l+d,r) if i else (l,r+d) for d in '123' if legal((l if i else r)+d)]
  assert kids
  todo.extend(kids)
 return out

def main():
 X=json.loads(Path(sys.argv[1]).read_text())
 records=[]
 for width,j,w,z,a,b in sorted(deficit(X),reverse=True)[:100]:
  t=(a+b)//2; d=max(1,width//100)
  out=prune(w,z,t-d,t+d,12,10000)
  if out:
   records.append([j,w,z,t-d,t+d,len(out)])
   print(records[-1],flush=True)
   if len(records)==12:break
 Path(sys.argv[2]).write_text(json.dumps(records,indent=2)+'\n')

if __name__=='__main__':main()
