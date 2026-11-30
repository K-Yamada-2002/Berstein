from pathlib import Path
import hashlib,json,re,subprocess,sys,time,os

d=Path(__file__).resolve().parent
binder=d.parent/'num_20261128_2200'/'src'/'bind.py'
mate=d/'ref'/'adaptive'/'bind-mixed.py'
src=Path(sys.argv[1]); name=sys.argv[2];depth=int(sys.argv[3]);rounds=int(sys.argv[4])
headers=Path('candidate.dat').open().readline().split()
_,S,E,K,H,T,P,_=headers
S,K,H,T=map(int,(S,K,H,T)); B=H-K+1
b=bytearray(src.read_bytes());assert len(b)==S*S*B*T
pat=r'uncovered adopted row\(s\): geometry=(\d+) bin=(-?\d+) types=((?:\d+,?)*) vertices='
def launch(*args,check=True):
 p=subprocess.run(list(map(str,args)),capture_output=True,text=True,check=False,env=dict(os.environ,PYTHONPATH=str(binder.parent)))
 if check and p.returncode:raise RuntimeError(p.stderr or p.stdout)
 return p
mixed=Path('roots.txt').is_file()
for j in range(rounds):
 start=time.monotonic();base=f"{name}-{j}";current=base+'.bin'; Path(current).write_bytes(b)
 specs=[('4.37338','4.373543','111332/121321'),('4.373540','4.3736768','111321/121331')] if not mixed else [('4.09999','4.10001',Path('roots.txt').read_text().strip())]
 file=[];parents=bytearray(len(b)); geoms=set(); counts=[]
 for i,(lo,hi,roots) in enumerate(specs):
  n=f'{base}-{i}.json'; p=launch(sys.executable,'-B',mate if mixed else binder,'candidate',current,depth,lo,hi,roots,n)
  rows=json.loads(Path(n).read_text());file.append(n);counts.append(json.loads(p.stdout))
  for _,_,_,_,g,k,t,o,last in rows:
   assert all(b[v] for v in range(o,o+last-t+1))
   parents[o:o+last-t+1]=b'\x01'*(last-t+1);geoms.add(g)
 rc=launch(sys.executable,'-B',d/'bind-union.py',current,specs[0][0],specs[-1][1],base,*file)
 cover=json.loads(rc.stdout)
 print(json.dumps(dict(phase="binding",j=j,candidate_counts=[z['pieces'] for z in counts],binding=cover,sha=hashlib.sha256(b).hexdigest())),flush=True)
 if not cover['full']:
  Path(name+'.last.bin').write_bytes(b);break
 pname=name+'-parents.bin'; Path(pname).write_bytes(parents)
 fail=set(); scanned=0
 if geoms:
  p=launch(d/'audit','candidate.dat',current,min(geoms),max(geoms)+1,pname,check=False)
  if p.returncode not in (0,1):raise RuntimeError(p.stderr)
  z=json.loads(p.stdout.splitlines()[-1]); scanned=z['adopted_cells']; hits=re.findall(pat,p.stderr)
  assert len(hits)==z['failed_cells']
  for g,k,ts in hits:
   for t in ts.strip(',').split(','):
    v=(int(g)*B+int(k)-K)*T+int(t)
    assert parents[v] and b[v];fail.add(v)
 print(json.dumps(dict(phase="immediate",j=j,geoms=len(geoms),cells=scanned,failed=len(fail),
                    elapsed=time.monotonic()-start,failed_atoms=sorted(fail))),flush=True)
 if not fail:Path(name+'.last.bin').write_bytes(b);break
 for v in fail:b[v]=0
else:
 Path(name+'.last.bin').write_bytes(b)
