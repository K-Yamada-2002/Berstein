from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as Q
from pathlib import Path
import hashlib,json,subprocess,sys,time
mask,cands=sys.argv[1:3];N=Path(mask).stat().st_size
L,H=map(Q,('4.128222908932552','4.128222908945686'))
d=Path('root-demand');d.mkdir(exist_ok=True)
d0=json.load(open(cands)); rows=[z for z in d0 if Q(z[0])<=L<H<=Q(z[1])]
rows.sort(key=lambda z:(abs(z[5]),z[8]-z[6],len(z[2])+len(z[3])))
keep=[];geoms=set()
for z in rows:
 if z[4] in geoms:continue
 geoms.add(z[4]);keep.append(z)
 if len(keep)==28:break
Path('root-demand/plan.json').write_text(json.dumps(keep))
def run(r):
 l,h,a,b,g,k,t,off,last=r
 q=bytearray(N);q[off:off+last-t+1]=b'\1'*(last-t+1);p=d/f'g{g}.parents';p.write_bytes(q)
 st=time.monotonic()
 guard=subprocess.run(['python','../../num_20261128_2200/src/guard-finite.py','131,213,312,313','16','206411/50000',a+'/'+b],text=True,capture_output=True)
 if guard.returncode:return dict(root=r,guard=False,err=guard.stderr)
 with open(d/f'g{g}.log','w') as f,open(d/f'g{g}.err','w') as e:
  z=subprocess.run(['timeout','48','../palindrome/demand-memo','candidate.dat',mask,str(p),'380','8',str(d/f'g{g}.subset')],stdout=f,stderr=e)
 logs=[json.loads(j) for j in (d/f'g{g}.log').read_text().splitlines()]
 return dict(root=r,guard=True,code=z.returncode,sha=hashlib.sha256(q).hexdigest(),last=logs[-1] if logs else None,num_reports=len(logs),seconds=time.monotonic()-st)
with ThreadPoolExecutor(max_workers=2) as p:
 for v in p.map(run,keep):print(json.dumps(v),flush=True)
