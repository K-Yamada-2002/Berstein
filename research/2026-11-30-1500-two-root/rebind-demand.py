"""Carry exact failed-row hints forward, reroute target roots, then verify the fixed subset independently."""
from pathlib import Path
import hashlib,json,subprocess,sys,time,os
root=Path(__file__).resolve().parent
src=root.parent/'num_20261128_2200'/'src'; bind=src/'bind.py'; mixed=Path('roots.txt').exists()
P=Path(sys.argv[1]).read_bytes(); b=bytearray(P)
targetL,targetH,tag,tries,limit=sys.argv[2:]; tries,limit=int(tries),float(limit)
edge=sys.argv[0]
start=time.monotonic()
env=dict(os.environ,PYTHONPATH=str(src))
def run(*args):
 p=subprocess.run(list(map(str,args)),env=env,capture_output=True,text=True)
 if p.returncode:raise RuntimeError(p.stderr or p.stdout)
 return p.stdout
for j in range(tries):
 name=f"{tag}-r{j}"
 snap=name+'.bin';Path(snap).write_bytes(b); specs=[(targetL,targetH,Path('roots.txt').read_text().strip())] if mixed else [(targetL,"4.373543","111332/121321"),("4.373540",targetH,"111321/121331")]
 files=[]
 for i,(lo,hi,roots) in enumerate(specs):
  n=name+f'-{i}.json';files.append(n)
  run(sys.executable,'-B',(root/'ref'/'adaptive'/'bind-mixed.py') if mixed else bind,'candidate',snap,3,lo,hi,roots,n)
 cover=json.loads(run(sys.executable,'-B',root/'bind-union.py',snap,targetL,targetH,name,*files))
 print(json.dumps(dict(j=j,cover=cover,sha=hashlib.sha256(b).hexdigest(),elapsed=time.monotonic()-start)),flush=True)
 if not cover['full']:break
 run(sys.executable,'-B',root/'trim-root-exact.py','candidate',snap,name+'.chain.json',name+'-exact')
 tool=[str(root/'demand'),'candidate.dat',snap,name+'-exact.demand.bin','100000','45',name+'.subset.bin']
 remaining=max(1,limit-(time.monotonic()-start))
 p=subprocess.run(['timeout',str(min(remaining,260)),*tool],env=env,capture_output=True,text=True)
 Path(name+'.demand.log').write_text(p.stdout+'\n'+p.stderr)
 bad=set()
 for l in p.stdout.splitlines():
  try:z=json.loads(l)
  except Exception:continue
  if 'failed_row' in z:bad.add(z['failed_row'])
 print(json.dumps(dict(j=j,rc=p.returncode,deleted=len(bad),tail=p.stdout.splitlines()[-1:])),flush=True)
 if p.returncode==0:break # must run independent all-geometry verifier separately
 if not bad or time.monotonic()-start>limit:break
 for i in bad:
  assert b[i]==1
  b[i]=0
Path(tag+'.last.bin').write_bytes(b)
