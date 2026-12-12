import json,mmap,sys,subprocess,os,tempfile
from pathlib import Path
d,g,b,t,*children=sys.argv[1:];d=Path(d);g,b,t=map(int,(g,b,t));f=d/'candidate.dat'
x=f.open().readline().split();n,lo,hi,k=map(int,(x[1],x[3],x[4],x[5]))
assert 0<=g<n*n and lo<=b<=hi and 0<=t<k
z=(g*(hi-lo+1)+b-lo)*k+t; span=n*n*(hi-lo+1)*k
c=Path(children[0]) if children else d/'projected.bin'
assert c.stat().st_size==span
with c.open('rb') as stream:
 stream.seek(z); bit=stream.read(1)[0]
with tempfile.NamedTemporaryFile(dir=d) as p:
 p.truncate(span);p.seek(z);p.write(b'\1');p.flush()
 r=subprocess.run(['./stock-reclose',str(f),str(c),str(g),str(g+1),p.name],text=True,capture_output=True)
 assert r.returncode in (0,1) and r.stdout
 j=json.loads(r.stdout.splitlines()[-1])
 assert j['adopted_rows']==1 and j['passed']==(r.returncode==0)
 print(json.dumps(dict(geometry=g,bin=b,type=t,atom=z,projected_bit=bit,stock=j,diagnostic=r.stderr)))
