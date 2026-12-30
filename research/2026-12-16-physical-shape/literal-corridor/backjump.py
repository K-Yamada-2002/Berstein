"""Backjump from certified leaf-local exclusions to nearby donor ancestors."""
import importlib.util
from pathlib import Path
import json,sys,time
spec=importlib.util.spec_from_file_location("target",Path(__file__).with_name("target-first.py"))
target=importlib.util.module_from_spec(spec);spec.loader.exec_module(target)
from corridor import lattice,dec,union
def leaf_paths(D):
 def go(w,z,a,b,t,path):
  if t[0]=='leaf':yield (w,z,a,b,path)
  elif t[0]=='split':
   _,m,L,R=t
   yield from go(w,z,a,m,L,path);yield from go(w,z,m,b,R,path)
  else:
   _,p,q,C=t
   yield from go(p,q,a,b,C,path+[(w,z)])
 yield from go(*D['root'],*map(lattice,D['band']),D['tree'],[])
def main():
 D=json.loads(Path(sys.argv[1]).read_text());out=[]
 L=list(leaf_paths(D))
 depth,beam=map(int,sys.argv[3:5]); t0=time.monotonic()
 for i,X in enumerate(json.loads(Path(sys.argv[2]).read_text())):
  j,w,z,a,b,_=X
  p,q,A,B,path=L[j]
  assert (p,q)==(w,z) and A<=a<b<=B
  for back,(u,v) in enumerate(reversed(path),1):
   solve,stats=target.solver(depth,4,1,beam)
   try: cert=solve(u,v,a,b,depth)
   except OverflowError: cert=()
   solve.cache_clear()
   if not target.remaining(a,b,cert):
    out.append((i,j,back,u,v,a,b,cert))
    print(i,j,back,round(time.monotonic()-t0,3),dict(stats),flush=True)
    break
  else:print(i,j,'not repaired',flush=True)
 Path(sys.argv[5]).write_text(json.dumps(dict(depth=depth,total=4,trim=1,
    regions=out),separators=(',',':'))+'\n')
if __name__=='__main__': main()
