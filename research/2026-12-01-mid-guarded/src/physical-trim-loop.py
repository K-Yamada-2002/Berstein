"""Iterate exact first physical check and subsequent independent attrition, never infer closure from the former."""
from pathlib import Path
import os,sys,re,subprocess as sp,time,json,hashlib
S=Path(sys.argv[1]).resolve();graph=sys.argv[2];startseed=Path(sys.argv[3]);chain=Path(sys.argv[4]);atom=sys.argv[5]; sec=int(sys.argv[6]);batch=Path(sys.argv[7]).resolve()
head=Path(graph+'.dat').read_text().splitlines()[0].split();L,H,T=map(int,head[3:6]);B=H-L+1
base=bytearray(startseed.read_bytes());now=time.monotonic()
for i in range(12):
 tag=f'opt-{i:02}';seed=Path(tag+'.seed.bin');seed.write_bytes(base)
 cmd=[sys.executable,'-B',str(S/'physical-graft.py'),graph,str(seed),str(chain),'0',atom,tag]
 x=sp.run(cmd,capture_output=True,text=True,check=True)
 Path(tag+'.physical.log').write_text(x.stdout)
 log=json.loads(x.stdout.splitlines()[-1])
 report=dict(stage=i,seed_sha256=hashlib.sha256(base).hexdigest(),inner=log['inner'],outer=log['outer'])
 print(json.dumps(report),flush=True)
 if not log['inner']['full']:break
 sp.run(['node',str(S/'audit-physical.mjs'),graph+'.dat',graph+'.json',str(seed),tag+'.json',tag+'.bin'],check=True,
  stdout=Path(tag+'.audit.log').open('w'))
 limit=sec-(time.monotonic()-now)
 if limit<40:break
 cmd=[str(batch),graph+'.dat',str(seed),tag+'.bin','260',tag+'.verified','regular']
 x=sp.run(cmd,capture_output=True,text=True,timeout=limit,env={**os.environ,'PREFER_REUSE':'1'})
 Path(tag+'.closure.log').write_text(x.stdout);Path(tag+'.closure.err').write_text(x.stderr)
 vals=re.findall(r'geometry=(\d+) bin=(-?\d+) types=([\d,]+)',x.stderr)
 fail={(int(g)*B+int(k)-L)*T+int(t) for g,k,ts in vals for t in ts.strip(',').split(',')}
 print(json.dumps(dict(stage=i,closure_return=x.returncode,deaths=len(fail),last_log=x.stdout.splitlines()[-1:])),flush=True)
 if x.returncode==0:
  print("finite candidate closed: require independent full proof replay",flush=True);break
 assert x.returncode in (1,3)
 if not fail:break
 assert all(base[a]==1 for a in fail)
 for a in fail:base[a]=0
 Path(tag+'.losses.txt').write_text(''.join(str(x)+'\n' for x in sorted(fail)))
