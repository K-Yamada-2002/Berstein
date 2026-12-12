"""Probe stock rows with the same old geometry at the exact changed guard."""
from pathlib import Path
import mmap,sys,json,subprocess as sp
old,new,stock=Path(sys.argv[1]),Path(sys.argv[2]),str(Path(sys.argv[3]).resolve())
O=json.loads((old/'candidate.json').read_text());N=json.loads((new/'candidate.json').read_text())
n0=len(O['geometry']);n=len(N['geometry'])
H=(new/'candidate.dat').open().readline().split();L,U,T=map(int,(H[3],H[4],H[5]));B=U-L+1
p=new/'rare-child.parent'; bm=new/'projected.bin'
def ix(g,k,t):return (g*B+k-L)*T+t
with p.open('w+b') as f,bm.open('rb') as a:
 f.truncate(n*n*B*T)
 with mmap.mmap(f.fileno(),0) as m,mmap.mmap(a.fileno(),0,access=mmap.ACCESS_READ) as b:
  out=[]
  for g,k,t in ((6476,-83,9),(6476,-83,10),(14839,-3,14)):
   i,j=divmod(g,n0);P,Q=O['copied_base_states'][i][0],O['copied_base_states'][j][0]
   I=[a for a,v in enumerate(N['copied_base_states'])if v[0]==P];J=[a for a,v in enumerate(N['copied_base_states'])if v[0]==Q]
   seen=[]
   for i in I:
    for j in J:
     h=i*n+j;offset=ix(h,k,t)
     if not b[offset]:continue
     m[offset]=1;m.flush()
     c=sp.run([stock,str(new/'candidate.dat'),str(bm),str(h),str(h+1),str(p)],capture_output=True,text=True)
     assert c.returncode in (0,1),c.stderr
     s=json.loads(c.stdout.splitlines()[-1])
     assert s['adopted_rows']==1 and s['passed']==(c.returncode==0)
     e=dict(dest=[h,k,t],right_suffix=N['copied_base_states'][j][1],passed=s['passed'],failed_cells=s['failed_cells'])
     seen.append(e);m[offset]=0
   out.append(dict(old=[g,k,t],base_sides=[P,Q],new_candidates=seen))
  print(json.dumps(out,indent=2))
p.unlink()
