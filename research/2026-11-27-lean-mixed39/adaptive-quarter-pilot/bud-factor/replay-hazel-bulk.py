#!/usr/bin/env python3
"""A restartable fixed-input batch replay. The emitter is untrusted.
Only full accepted selected-cached runs advance the accepted-ID ledger.
A failed row is removed from the attempt, not counted; a later exact
certificate may be tried. Traces are reproducible, and only digests of
successfully accepted traces and complete receipts remain on disk.
"""
from pathlib import Path
import argparse,concurrent.futures,hashlib,json,os,re,subprocess,sys,time,threading
p=argparse.ArgumentParser()
p.add_argument('build',type=Path);p.add_argument('plan',type=Path);p.add_argument('out',type=Path)
p.add_argument('--lean',required=True,type=Path);p.add_argument('--native-exe',type=Path)
p.add_argument('--emitter',required=True,type=Path);p.add_argument('--original',type=Path)
p.add_argument('--workers',type=int,default=4);p.add_argument('--seconds',type=float,default=3600)
p.add_argument('--batch-limit',type=int);p.add_argument('--start',type=int,default=0)
a=p.parse_args()
build,plan,out=a.build.resolve(),a.plan.resolve(),a.out.resolve()
out.mkdir(exist_ok=True,parents=True)
lean=a.lean.resolve();native=a.native_exe.resolve() if a.native_exe else None
emitter=a.emitter.resolve();original=a.original.resolve() if a.original else None
clock=time.monotonic();deadline=clock+a.seconds
sha=lambda f: hashlib.sha256(Path(f).read_bytes()).hexdigest()
def hash_stream(f):
 h=hashlib.sha256()
 with open(f,'rb') as s:
  for b in iter(lambda:s.read(1<<20),b''):h.update(b)
 return h.hexdigest()
record=json.loads((plan/'plan.json').read_text())
assert hash_stream(build/'hazel-rows')==record['rows_sha256']
assert hash_stream(build/'hazel-chart')==record['chart_sha256']
manifest=out/'checker-build.sha256'
lines=[]
for f in sorted(build.rglob('*')):
 if f.is_file() and f.suffix in ('.lean','.olean'):
  lines.append(f'{sha(f)}  {f.relative_to(build)}\n')
if native:lines.append(f'{hash_stream(native)}  native-executable\n')
lines += [f'{hash_stream(emitter)}  emitter-executable\n',f'{hash_stream(lean)}  lean-executable\n']
if original:lines.append(f'{hash_stream(original)}  original-executable\n')
mtext=''.join(lines)
if manifest.exists(): assert manifest.read_text()==mtext
else: manifest.write_text(mtext)
buildhash=sha(manifest)
lock=threading.Lock()
def say(*v):
 with lock:print(*v,flush=True)
def ids_write(f,ids):f.write_text(''.join(f'{i}\n' for i in ids))
def complete(lines):
 slots=1;opened=False
 for line in lines[1:]:
  t=line.split()
  if not t:return False
  if t[0]=='B':
   if opened or slots<=0:return False
   slots-=1;opened=True
  elif t[0]=='D':
   if not opened:return False
  elif t[0] in ('E','S'):
   if not opened:return False
   opened=False
   if t[0]=='S':slots+=2
  else:return False
 return slots==0 and not opened
def split_trace(src,good,requested,omit=frozenset()):
 got=[];bad=[];seen=[];lines=[]
 def flush(g):
  if not lines:return
  r=int(lines[0].split()[1]);seen.append(r)
  if r not in omit:
   if complete(lines):g.writelines(lines);got.append(r)
   else:bad.append(r)
 with src.open()as f,good.open('w')as g:
  for line in f:
   if line.startswith('R '):
    flush(g);lines=[]
   lines.append(line)
  flush(g)
 assert seen==requested,('emitter trace identity',len(seen),len(requested))
 return got,bad
def lean_run(trace,ids,parts,d,tag):
 idfile=d/f'{tag}.ids';ids_write(idfile,ids)
 log=d/f'{tag}.lean.txt';err=d/f'{tag}.lean.stderr'
 cmd=[str(native)] if native else [str(lean),'--run','HazelStreamReplay.lean']
 cmd+=['hazel-rows','hazel-chart',str(trace),str(idfile),str(parts),'selected-cached']
 started=time.monotonic()
 with log.open('w')as o,err.open('w')as e:
  rc=subprocess.run(cmd,cwd=build,stdout=o,stderr=e).returncode
 if rc:
  data=err.read_text()+'\n'+log.read_text()
  hit=re.search(r'row (\d+):',data)
  return None,int(hit[1]) if hit else None
 match=re.search(r'selected-cached: \{ rows := (\d+), boxes := (\d+), donors := (\d+), leaves := (\d+), splits := (\d+) \}',log.read_text())
 assert match and int(match[1])==len(ids),('count mismatch',log)
 rec=dict(status='accepted-selected',rows_sha256=record['rows_sha256'],chart_sha256=record['chart_sha256'],
   ids_sha256=sha(idfile),trace_sha256=hash_stream(trace),checker_build_manifest_sha256=buildhash,
   shape_parts=parts,count=len(ids),first=ids[0],last=ids[-1],boxes=int(match[2]),donors=int(match[3]),
   leaves=int(match[4]),splits=int(match[5]),receipt_sha256=sha(log),elapsed=round(time.monotonic()-started,3),
   execution='native-exe' if native else 'lean-run')
 (d/f'{tag}.receipt.json').write_text(json.dumps(rec,indent=2)+'\n')
 return rec,None
def batch(entry):
 name=Path(entry['file']).stem;d=out/name;d.mkdir(exist_ok=True)
 ids=list(map(int,(plan/entry['file']).read_text().split()))
 assert sha(plan/entry['file'])==entry['sha256'] and len(ids)==entry['count']
 # Only recorded success receipts are resumed; verify their actual ids.
 accepted=set()
 for recpath in d.glob('*.receipt.json'):
  rec=json.loads(recpath.read_text());ip=d/recpath.name.replace('.receipt.json','.ids')
  log=d/recpath.name.replace('.receipt.json','.lean.txt')
  assert rec['checker_build_manifest_sha256']==buildhash and sha(ip)==rec['ids_sha256'] and sha(log)==rec['receipt_sha256']
  q=list(map(int,ip.read_text().split()));assert len(q)==rec['count'] and not accepted.intersection(q)
  accepted.update(q)
 assert accepted<=set(ids)
 remaining=[i for i in ids if i not in accepted]
 if not remaining:return len(ids)
 # Tight zero-aware arithmetic first, then higher-resolution fallback,
 # then original zero-aware search. Every successful tree is checked
 # by the SAME independent Lean code; failures never add IDs.
 modes=[(emitter,16,'tight16'),(emitter,32,'tight32'),(emitter,64,'tight64')]
 if original:modes.append((original,16,'original16'))
 for exe,parts,modeTag in modes:
  if not remaining or time.monotonic()>deadline:break
  tag=modeTag+'-'+hashlib.sha256((''.join(f'{i}\n' for i in remaining)).encode()).hexdigest()[:12]
  req=d/f'{tag}.requested.ids';ids_write(req,remaining)
  raw=d/f'{tag}.raw.trace';genlog=d/f'{tag}.emitter.txt'
  with raw.open('w')as o,genlog.open('w')as e:
   rc=subprocess.run([str(exe),'hazel-chart','hazel-rows',str(parts),'8',str(req)],cwd=build,stdout=o,stderr=e).returncode
  if rc not in (0,2):raise RuntimeError(f'emitter crash {name} {tag} {rc}')
  trace=d/f'{tag}.complete.trace'
  good,bad=split_trace(raw,trace,remaining)
  excluded=set()
  for attempt in range(25):
   if not good:break
   attempttag=f'{tag}-{attempt:02d}'
   rec,badid=lean_run(trace,good,parts,d,attempttag)
   if rec:
    (d/f'{attempttag}.emitter-mode.txt').write_text(str(tag)+'\n')
    accepted.update(good);say(name,tag,'accepted',len(good),'donors',rec['donors'],'seconds',rec['elapsed'])
    break
   if badid not in good:
    say(name,tag,'unclassified Lean rejection, see log');break
   say(name,tag,'Lean rejected',badid)
   excluded.add(badid)
   good,bad=split_trace(raw,trace,remaining,excluded)
  raw.unlink();trace.unlink()
  remaining=[i for i in ids if i not in accepted]
  ids_write(d/'remaining.ids',remaining)
 ids_write(d/'accepted.ids',sorted(accepted))
 if not remaining:
  (d/'complete.json').write_text(json.dumps(dict(count=len(ids),sha256=sha(d/'accepted.ids')),indent=2)+'\n')
 say(name,'total',len(accepted),'remaining',len(remaining))
 return len(accepted)
entries=record['batches'][a.start:]
if a.batch_limit is not None:entries=entries[:a.batch_limit]
next_index=0;running={};errors=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as pool:
 while running or next_index<len(entries):
  while len(running)<a.workers and next_index<len(entries) and time.monotonic()<deadline:
   q=entries[next_index];next_index+=1
   running[pool.submit(batch,q)]=q
  if not running:break
  done,_=concurrent.futures.wait(running,return_when=concurrent.futures.FIRST_COMPLETED)
  for f in done:
   q=running.pop(f)
   try:f.result()
   except Exception as e:errors.append((q['file'],repr(e)));say('ERROR',q['file'],repr(e))
accepted=[]
for d in sorted(out.iterdir()):
 if d.is_dir():
  for recp in d.glob('*.receipt.json'):
   rec=json.loads(recp.read_text());ip=d/recp.name.replace('.receipt.json','.ids')
   assert rec['checker_build_manifest_sha256']==buildhash and rec['ids_sha256']==sha(ip)
   ids=list(map(int,ip.read_text().split()));assert len(ids)==rec['count']
   accepted.extend(ids)
assert len(set(accepted))==len(accepted)
accepted.sort();ids_write(out/'accepted.ids',accepted)
wanted=set(map(int,(build/'nonempty-ids.txt').read_text().split()))
assert set(accepted)<=wanted
ids_write(out/'remaining.ids',sorted(wanted-set(accepted)))
summary=dict(accepted=len(accepted),remaining=len(wanted)-len(accepted),total=len(wanted),accepted_sha256=sha(out/'accepted.ids'),errors=errors,seconds=round(time.monotonic()-clock,3))
(out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
say('SUMMARY',summary)
