"""Split only unresolved windows and backjump without changing the certified rest."""
from backjump import *

def repair(src,base,out,rollback,parts,cap):
 D=json.loads(Path(base).read_text());X=json.loads(Path(src).read_text());L=list(leaf_paths(D))
 ret=[]; t0=time.monotonic()
 for j in X['missing']:
  l,r,a,b,path=L[j]; misses=0
  for i in range(parts):
   A,B=a+(b-a)*i//parts,a+(b-a)*(i+1)//parts
   for d,(u,v) in enumerate([(l,r)]+list(reversed(path))[:rollback]):
    solve,stats=target.solver(X['extra']+d,X['total'],X['trim'],cap)
    try:got=solve(u,v,A,B,X['extra']+d)
    except OverflowError:got=()
    solve.cache_clear()
    if not target.remaining(A,B,got):
     ret.append((j,d,u,v,A,B,got));break
   else:
    print('miss',j,i,dict(stats),flush=True);misses+=1
  print('leaf',j,'parts',parts,'misses',misses,'elapsed',round(time.monotonic()-t0,3),flush=True)
 Path(out).write_text(json.dumps(dict(extra=X['extra'], total=X['total'],trim=X['trim'],regions=ret),
   separators=(',',':'))+'\n')
if __name__=='__main__': repair(*sys.argv[1:4],*map(int,sys.argv[4:]))
