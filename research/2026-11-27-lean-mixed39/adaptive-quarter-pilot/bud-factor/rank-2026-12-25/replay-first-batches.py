"""Resume independently accepted first-rank row batches.
Every receipt binds the exact first-band input and sorted IDs to the
streamed trace, untrusted emitter result and verified Lean checker.
The ordinary Hazel acceptance and reach/guard proofs are separate.
"""
from pathlib import Path
import argparse, concurrent.futures as cf, hashlib, json, os, re, subprocess, time, sys
p=Path(__file__).resolve().parent
base=p.parent
rows=base/'restore/lean-core-restart/lean-build/hazel-rows'
chart=rows.with_name('hazel-chart')
first=base/'restore/rank-restart/inputs/first-rank.txt'
checker=base/'native-first/first-native'
def sha(path):
 h=hashlib.sha256()
 with open(path,'rb')as f:
  for b in iter(lambda:f.read(1<<20),b''):h.update(b)
 return h.hexdigest()
def validate_ids(path):
 raw=path.read_text().splitlines();ids=list(map(int,raw))
 assert ids and ids==sorted(set(ids)) and 0<=ids[0]<=ids[-1]<1478232
 return len(ids)
source_files=sorted((base/'newproof').glob('*.lean'))
runtime_inputs=(rows,chart,first,checker,p/'first-original',p/'first-tight')
out=p/'accepted';out.mkdir(exist_ok=True)
if (out/'pins.json').exists():
 pins=json.loads((out/'pins.json').read_text())
 # Reuse the fixed original pin for all pre-existing receipts. Only the
 # executed sources and binary/input digests are relevant on resume;
 # unrelated exploratory proof modules may have been improved meanwhile.
 for x in runtime_inputs:
  assert pins[x.name]==sha(x),f'changed replay input {x.name}'
 for name in ['HazelRankFirstBound.lean','HazelRankPartition.lean','HazelRankPackIO.lean',
              'HazelRankCached.lean','HazelRankFirstReplay.lean']:
  assert pins[name]==sha(base/'newproof'/name),f'changed checker source {name}'
else:
 pins={x.name:sha(x) for x in (*runtime_inputs,*source_files)}
 (out/'pins.json').write_text(json.dumps(pins,indent=2)+'\n')
def run_one(ids:Path,mode='original'):
 rank=int(ids.stem[4:6]); n=validate_ids(ids)
 stem=ids.stem
 receipt=out/(stem+'.json')
 if receipt.exists():
  old=json.loads(receipt.read_text())
  if old['ids_sha256']==sha(ids) and old['pins']==pins and old['rows']==n:
   return old
  raise RuntimeError('stale receipt '+stem)
 # This emitter order is deliberately the original simultaneous-rank
 # geometry first, not a change to the checker. Tight geometry is fallback.
 name=stem+'-'+mode
 fifo=out/(name+'.fifo')
 if fifo.exists():fifo.unlink()
 os.mkfifo(fifo)
 emitter=p/('first-'+mode)
 start=time.monotonic()
 h=hashlib.sha256()
 emitter_log=out/(name+'.emitter.log')
 lean_log=out/(name+'.lean.log')
 with open(emitter_log,'wb')as el,open(lean_log,'wb')as ll:
  ep=subprocess.Popen([str(emitter),str(chart),str(rows),'16',str(min(8,rank+3)),str(ids),str(first),str(rank)],stdout=subprocess.PIPE,stderr=el)
  lp=subprocess.Popen([str(checker),str(rows),str(chart),str(first),str(fifo),str(ids),str(rank),'selected-cached'],stdout=ll,stderr=ll)
  failure=None
  try:
   with open(fifo,'wb',buffering=0)as dest:
    while True:
     b=ep.stdout.read(1<<20)
     if not b:break
     h.update(b)
     v=memoryview(b)
     while v:
      written=dest.write(v)
      if not written:raise OSError('short FIFO write')
      v=v[written:]
  except BrokenPipeError:
   failure='checker closed trace before EOF'
   ep.terminate()
  finally:
   ep.stdout.close()
   er=ep.wait();lr=lp.wait()
   fifo.unlink(missing_ok=True)
 elapsed=time.monotonic()-start
 e=emitter_log.read_text();l=lean_log.read_text()
 m=re.search(r'"cells":(\d+).*?"failures":(\d+)',e)
 mm=re.search(r'\{ rows := (\d+), boxes := (\d+), donors := (\d+), leaves := (\d+), splits := (\d+) \}',l.replace('\n',' '))
 # Lean's repr output can wrap multiple lines, so normalize whitespace.
 if not mm: mm=re.search(r'rows\s*:=\s*(\d+),\s*boxes\s*:=\s*(\d+),\s*donors\s*:=\s*(\d+),\s*leaves\s*:=\s*(\d+),\s*splits\s*:=\s*(\d+)',l)
 if er or lr or failure or not m or int(m[1])!=n or int(m[2]) or not mm or int(mm[1])!=n:
  msg=dict(rank=rank,batch=stem,mode=mode,rows=n,emitter_exit=er,lean_exit=lr,failure=failure,elapsed_seconds=elapsed)
  (out/(name+'.failure.json')).write_text(json.dumps(msg,indent=2)+'\n')
  if mode=='original':
   print('fallback',stem,msg,flush=True)
   return run_one(ids,'tight')
  raise RuntimeError('failed '+str(msg))
 rec=dict(rank=rank,batch=stem,mode=mode,rows=n,boxes=int(mm[2]),donors=int(mm[3]),leaves=int(mm[4]),splits=int(mm[5]),ids_sha256=sha(ids),trace_sha256=h.hexdigest(),emitter_log_sha256=sha(emitter_log),lean_log_sha256=sha(lean_log),elapsed_seconds=elapsed,pins=pins)
 receipt.write_text(json.dumps(rec,indent=2)+'\n')
 print('accepted',stem,rec['rows'],rec['donors'],round(elapsed,1),flush=True)
 return rec
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('--workers',type=int,default=3)
 ap.add_argument('--ranks',type=int,nargs='+',default=list(range(1,14)))
 a=ap.parse_args()
 files=[f for r in a.ranks for f in sorted((p/'ids').glob(f'rank{r:02}-*.ids'))]
 bad=[]
 with cf.ThreadPoolExecutor(max_workers=a.workers)as pool:
  futures={pool.submit(run_one,f):f for f in files}
  for fut in cf.as_completed(futures):
   try:fut.result()
   except Exception as e:print('FAILED',futures[fut].name,str(e),flush=True);bad.append(futures[fut].name)
 print(json.dumps({'failed':bad,'batches':len(files)}),flush=True)
 return bool(bad)
if __name__=='__main__':sys.exit(main())
