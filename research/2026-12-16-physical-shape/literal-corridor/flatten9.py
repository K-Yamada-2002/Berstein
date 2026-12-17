"""Flatten a verified lift into disjoint absolute bands with ancestor paths."""
from backjump import *
from collections import defaultdict

def partition(rows,a,b,pos=0):
 rows=sorted(rows,key=lambda x:(x[pos],x[pos+1]))
 i=0
 while a<b:
  best=None;z=a
  while i<len(rows) and rows[i][pos]<=a:
   t=rows[i];i+=1
   if t[pos+1]>z:best=t;z=t[pos+1]
  assert best, (a,b)
  stop=min(z,b)
  yield a,stop,best
  a=stop

def paths(D,files):
 L=list(leaf_paths(D)); by=defaultdict(list)
 for file in files:
  X=json.loads(Path(file).read_text())
  for i,d,w,z,a,b,R in X['regions']:
   by[i].append((i,d,w,z,a,b,R))
 def go(w,z,a,b,R,anc):
  if not R:yield (w,z,a,b,anc);return
  for p,q,(_,_,u,v,T) in partition(R,a,b):
   yield from go(u,v,p,q,T,anc+[(w,z)])
 for j,(w,z,a,b,anc) in enumerate(L):
  for p,q,(_,d,l,r,_,_,R) in partition(by[j],a,b,4):
   yield from go(l,r,p,q,R,anc[:-d] if d else anc)
def main():
 D=json.loads(Path(sys.argv[1]).read_text())
 P=list(paths(D,sys.argv[3:]))
 assert all(len(p[4])==9 for p in P)
 Path(sys.argv[2]).write_text(json.dumps(P,separators=(',',':'))+'\n')
 print('leaves',len(P),'width',sum(b-a for _,_,a,b,_ in P),'min/max span',min(b-a for _,_,a,b,_ in P),max(b-a for _,_,a,b,_ in P))
if __name__=='__main__':main()
