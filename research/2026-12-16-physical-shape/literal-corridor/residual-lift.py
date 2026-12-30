"""Keep partially proved pieces and backjump only on residual target bands."""
from backjump import *

def main():
 D=json.loads(Path(sys.argv[1]).read_text());X=json.loads(Path(sys.argv[2]).read_text())
 cap,level=map(int,sys.argv[3:5]);out=[]; start=time.monotonic(); L=list(leaf_paths(D))
 for j in X['missing']:
  w,z,a,b,path=L[j]
  miss=[(a,b)]
  for d,(u,v) in enumerate([(w,z)]+list(reversed(path))[:level]):
   found=[]
   for A,B in miss:
    for n in range(2):
     # First try the full residual; if capped, subdivide exactly once.
     edges=[A,B] if n==0 else [A,(A+B)//2,B]
     good=False
     for C,D in zip(edges,edges[1:]):
      if C>=D:continue
      solve,ss=target.solver(X['extra']+d,X['total'],X['trim'],cap)
      try:got=solve(u,v,C,D,X['extra']+d)
      except OverflowError:got=()
      else:good=True
      solve.cache_clear()
      for p,q,rows in coalesce(got):
       out.append((j,d,u,v,p,q,rows));found.append((p,q))
     if good:break
   miss=[(p,q) for A,B in miss for p,q in union(found,A,B)]
   print(j,d,'missing',len(miss),'width',sum(q-p for p,q in miss),'seconds',round(time.monotonic()-start,3),flush=True)
   if not miss:break
 Path(sys.argv[5]).write_text(json.dumps(dict(extra=X['extra'],total=X['total'],trim=X['trim'],regions=out),separators=(',',':'))+'\n')

def coalesce(rows):
 cur=None
 for row in sorted(rows):
  a,b,*_=row
  if not cur or a>cur[1]:
   if cur:yield cur
   cur=[a,b,[row]]
  else:cur[1]=max(b,cur[1]);cur[2].append(row)
 if cur:yield cur

if __name__=='__main__':main()
