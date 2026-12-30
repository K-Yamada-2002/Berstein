"""Lift every depth-eight leaf target with certified rollback."""
from backjump import *
def main():
 D=json.loads(Path(sys.argv[1]).read_text())
 extra,rollback,move,trim,cap=map(int,sys.argv[2:7]);out=[];miss=[];t0=time.monotonic()
 for i,(w,z,a,b,path) in enumerate(D if isinstance(D,list) else leaf_paths(D)):
  for j,(u,v) in enumerate([(w,z)]+list(reversed(path))[:rollback]):
   solve,stats=target.solver(extra+j,move,trim,cap)
   try:got=solve(u,v,a,b,extra+j)
   except OverflowError:got=()
   solve.cache_clear()
   if not target.remaining(a,b,got):
    out.append((i,j,u,v,a,b,got))
    break
  else:miss.append(i);print('unsolved',i,dict(stats),flush=True)
  if (i+1)%10==0:print(i+1,len(out),len(miss),round(time.monotonic()-t0,3),flush=True)
 Path(sys.argv[7]).write_text(json.dumps(dict(extra=extra,rollback=rollback,total=move,trim=trim,regions=out,missing=miss),separators=(',',':'))+'\n')
 print('complete',len(out),len(miss),round(time.monotonic()-t0,3))
if __name__=='__main__':main()
