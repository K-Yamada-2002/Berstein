"""Finite descending iteration of the *unmodified* stock covering rule."""
from pathlib import Path
import sys,json,re,subprocess as sp,time
stock,graph,seed,out,rounds=map(str,sys.argv[1:])
header=Path(graph).open().readline().split()
n,L,H,T=map(int,(header[1],header[3],header[4],header[5]));B=H-L+1
assert n*n*B*T==Path(seed).stat().st_size
A=bytearray(Path(seed).read_bytes());N=A.count(1);assert N+A.count(0)==len(A)
R=re.compile(r'uncovered adopted row\(s\): geometry=(\d+) bin=(-?\d+) types=([\d,]+) vertices=\d+')
tmp=Path(out+'.workmask')
for i in range(1,int(rounds)+1):
 t=time.monotonic();tmp.write_bytes(A)
 p=sp.run([str(Path(stock).resolve()),graph,str(tmp),'0',str(n*n),str(tmp)],capture_output=True,text=True)
 assert p.returncode in (0,1),(p.returncode,p.stderr[-200:])
 o=json.loads(p.stdout.splitlines()[-1]);assert o['geometry_range']==[0,n*n] and o['adopted_rows']==N
 losses=[]
 for row in p.stderr.splitlines():
  m=R.fullmatch(row);assert m,row
  g,k,ty=m.groups();losses.extend((int(g)*B+int(k)-L)*T+int(j)for j in ty.strip(',').split(','))
 assert len(losses)==len(set(losses)) and all(A[a]==1 for a in losses)
 assert bool(losses)==(p.returncode==1) and bool(losses)==(not o['passed'])
 for a in losses:A[a]=0
 N-=len(losses)
 print(json.dumps(dict(round=i,removed=len(losses),remaining=N,cells=o['adopted_cells'],elapsed_seconds=round(time.monotonic()-t,3))),flush=True)
 if not losses or not N:break
Path(out).write_bytes(A)
tmp.unlink()
print(json.dumps(dict(empty=N==0,closed=not losses and N>0,remaining=N,rounds=i)))
