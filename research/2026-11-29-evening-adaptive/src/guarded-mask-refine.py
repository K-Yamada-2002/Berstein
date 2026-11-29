from pathlib import Path
from collections import defaultdict
import hashlib,json,re,subprocess,sys,time
root=Path(__file__).resolve().parent
scope=root.parent.parent
tool=scope/'num_20261128_2200'/'audit-delta'
trim=scope/'num_20261128_2200'/'src'/'refilter_trim.py'
inp,cand,lo,hi,prefix,passes=sys.argv[1:]
B=int(Path("candidate.dat").read_text().splitlines()[0].split()[4])-int(Path("candidate.dat").read_text().splitlines()[0].split()[3])+1
K=int(Path("candidate.dat").read_text().splitlines()[0].split()[3])
b=bytearray(Path(inp).read_bytes()); start=time.monotonic()
pat=r'uncovered adopted row\(s\): geometry=(\d+) bin=(-?\d+) types=((?:\d+,?)*) vertices='
for j in range(int(passes)):
 cur=f'{prefix}-r{j}.bin'; cjson=f'{prefix}-r{j}.json'
 Path(cur).write_bytes(b)
 r=subprocess.run([sys.executable,str(trim),'candidate',cur,lo,hi,cjson,cand],text=True,capture_output=True,check=True)
 items=json.loads(Path(cjson).read_text());select=bytearray(len(b)); geoms=set()
 for _,_,a,z,g,k,t,i,e in items:
  select[i:i+e-t+1]=b'\1'*(e-t+1);geoms.add(g)
 tmp=f'{prefix}-parents.bin';Path(tmp).write_bytes(select)
 failed=set(); cells=0
 for g in sorted(geoms):
  p=subprocess.run([str(tool),'candidate.dat',cur,str(g),str(g+1),tmp],text=True,capture_output=True)
  if p.returncode not in (0,1):raise RuntimeError(p.stderr)
  s=json.loads(p.stdout.splitlines()[-1]);cells+=s['adopted_cells']
  hits=re.findall(pat,p.stderr)
  assert len(hits)==s['failed_cells'],p.stderr
  for gg,k,ts in hits:
   for t in ts.strip(',').split(','):
    v=(int(gg)*B+(int(k)-K))*32+int(t);assert select[v]and b[v];failed.add(v)
 print(json.dumps(dict(pass_no=j,records=len(items),cells=cells,parent_atoms=sum(select),failed=len(failed),sha=hashlib.sha256(b).hexdigest(),geometry=r.stdout.strip(),secs=time.monotonic()-start)),flush=True)
 if not failed:break
 for v in failed:b[v]=0
