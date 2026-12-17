"""Try one earlier ancestor for the few failures under a tighter ratio chart."""
import json
import sys
from pathlib import Path
from importlib.machinery import SourceFileLoader

def main():
 base=Path(__file__).resolve().parent
 s=SourceFileLoader("tight",str(base/"balanced-75.py")).load_module()
 T=json.loads(Path(sys.argv[1]).read_text());D=json.loads(Path(sys.argv[2]).read_text())
 n=0
 for j,t in enumerate(D['tests']):
  i,k,u,v,a,b,R=t
  if not s.union([(p,q) for p,q,*_ in R],a,b):continue
  w,z,aa,bb,L=T[i]
  assert (a,b)==(aa,bb)
  for h in range(k-1,max(k-4,0),-1):
   p,q=L[h-1]
   R,m=s.trial(p,q,a,b,10-h,D['mode'],18000)
   if not s.union([(x,y) for x,y,*_ in R],a,b):
    D['tests'][j]=(i,h,p,q,a,b,R);n+=1
    print(i,'earlier by',k-h,'calls',m)
    break
  else:print(i,'unresolved')
 Path(sys.argv[3]).write_text(json.dumps(D,separators=(',',':'))+'\n')
 print('repaired',n)
if __name__=='__main__':main()
