"""Check concrete roots against each *completed* mask in a running experiment; no closure claim."""
import os,time,sys,json,subprocess,hashlib
from pathlib import Path
W=Path(__file__).resolve().parent
Q=W.parent/'num_20261128_2200'/'src'
name,graph,job,lo,hi,roots,depth,maxs=sys.argv[1:]
p=W/name; deadline=time.monotonic()+int(maxs)
f=p/(job+'.checkpoint.bin'); finish=p/job
snap=p/(job+'.observed.bin'); prev=""
while time.monotonic()<deadline:
 if not f.exists():
  time.sleep(10);continue
 b=f.read_bytes()
 h=hashlib.sha256(b).hexdigest()
 if h!=prev:
  prev=h;snap.write_bytes(b)
  out=p/(job+'.latest-candidates.json')
  a=subprocess.run([sys.executable,str(Q/'bind.py'),str(p/graph),str(snap),depth,lo,hi,roots,str(out)],capture_output=True,text=True)
  print(json.dumps(dict(utc=time.strftime('%FT%TZ',time.gmtime()),chart=graph,atoms=b.count(1),sha=h,bind=a.stdout.strip(),bind_error=a.stderr.strip())),flush=True)
 if finish.exists():break
 time.sleep(20)
