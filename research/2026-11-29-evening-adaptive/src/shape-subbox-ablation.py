from pathlib import Path
import subprocess,sys,time,json
source,children,base,binno,t,n=sys.argv[1:];n=int(n);seed=Path(base).read_bytes();t=int(t);binno=int(binno)
rows=Path(source).read_text().splitlines()
_,S,E,L,H,T,P,_=rows[0].split();S,E,L,H,T,P=map(int,(S,E,L,H,T,P))
g=541; B=H-L+1
a,b=divmod(g,S)
assert a!=b and len(seed)==S*S*B*T
i=1+T+P+(H-L+2); shape={}
for j in range(S):
 i+=1; r=rows[i].split();assert len(r)==5
 if j in (a,b):shape[j]=(i,r)
 i+=1+int(r[-1])+E
assert i==len(rows)
parents=bytearray(len(seed));idx=(g*B+binno-L)*T+t;parents[idx]=1
pname=f'shape-parent-{binno}.bin';Path(pname).write_bytes(parents)
def partition(s,c):
 i,w=shape[s];r=w.copy();lo,hi=map(int,w[1:3])
 l=lo+(hi-lo)*c//n;h=lo+(hi-lo)*(c+1)//n
 r[1:3]=map(str,(l,h))
 return i,' '.join(r),(l,h)
start=time.monotonic()
for x in range(n):
 for y in range(n):
  z=rows.copy();i,h,p=partition(a,x);z[i]=h;i,h,q=partition(b,y);z[i]=h
  dat=f'shape-probe-{binno}.dat';Path(dat).write_text('\n'.join(z)+'\n')
  run=subprocess.run(['../alternate/audit-delta-safe',dat,children,str(g),str(g+1),pname],capture_output=True,text=True)
  if run.returncode not in (0,1):raise RuntimeError(run.stderr)
  print(json.dumps(dict(x=x,y=y,shapes=[p,q],passed=run.returncode==0,details=json.loads(run.stdout.splitlines()[-1]),elapsed=time.monotonic()-start)),flush=True)
