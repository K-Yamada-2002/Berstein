"""Exact identity and replay join for all rank-seven rows."""
from pathlib import Path
import hashlib,json,re,subprocess
p=Path(__file__).resolve().parent
q=p/'r7safe'
def digest(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  for b in iter(lambda:f.read(1<<20),b''):h.update(b)
 return h.hexdigest()
def ids(path):
 a=[int(x) for x in path.read_text().splitlines()];assert a==sorted(set(a));return a
def trace_ids(paths):
 h=hashlib.sha256();out=[];proc=subprocess.Popen(['zstd','-dc',*map(str,paths)],stdout=subprocess.PIPE)
 for l in proc.stdout:
  h.update(l)
  if l.startswith(b'R '):out.append(int(l.split()[1]))
 assert proc.wait()==0
 return out,h.hexdigest()
def counts(log):
 s=log.read_text();m=re.search(r'rank 7 (?:selected-cached|selected): \{ rows := (\d+), boxes := (\d+), donors := (\d+), leaves := (\d+), splits := (\d+) \}',s)
 assert m,log;return list(map(int,m.groups()))
full=ids(p/'rank07.ids')
first=[]
for l in (p/'../restored/data19/first19.txt').open():
 r,i,*_=map(int,l.split())
 if r==7:first.append(i)
 if r>7:break
assert full==first and len(full)==403643
source_sha=digest(p/'rank07.ids')
# Previous 100k and newly split second 100k, then 20k bounded batches.
partitions=[(0,100000),*[(a,a+20000)for a in range(100000,400000,20000)],(400000,403643)]
parts=[];seen=[];total=[0]*5
for a,b in partitions:
 base=p/f'rank07-{a}-{b}';ii=Path(str(base)+'.ids');tt=Path(str(base)+'.trace.zst')
 ls=ids(ii);assert ls==full[a:b];seen+=ls
 trace,raw=trace_ids([tt]);assert trace==ls
 if a>=100000 and a<200000:
  ll=Path(str(base)+'.selected.log');ee=Path(str(base)+'.selected.exit');assert ee.read_text().strip()=='0 0'
 else:
  ll=Path(str(base)+'.lean.log');ee=Path(str(base)+'.exit');assert ee.read_text().strip()=='0 0 0 0'
  rec=json.loads(Path(str(base)+'.receipt.json').read_text());assert rec['source_sha256']==source_sha
  for f,h in rec['sha256s'].items():assert digest(p/f)==h
 c=counts(ll);assert c[0]==b-a;total=[x+y for x,y in zip(total,c)]
 parts.append(dict(start=a,end=b,rows=c[0],boxes=c[1],donors=c[2],leaves=c[3],splits=c[4],ids_sha256=digest(ii),trace_sha256=digest(tt),raw_trace_sha256=raw,log_sha256=digest(ll),exit_sha256=digest(ee)))
assert seen==full
source2=p/'rank07-100000-200000.trace.zst'
t2,raw2=trace_ids([source2]);ts,raws=trace_ids([p/f'rank07-{a}-{a+20000}.trace.zst' for a in range(100000,200000,20000)])
assert t2==ts==full[100000:200000] and raw2==raws
# Exact original source of flag-only replays (the second 100k original,
# not an independently substituted stream).
base_ranges=[(0,100000),(100000,200000),*[(a,a+20000)for a in range(200000,400000,20000)],(400000,403643)]
source,raw_all=trace_ids([p/f'rank07-{a}-{b}.trace.zst' for a,b in base_ranges]);assert source==full
parts2=[];covered=set()
for mode in ('clear','bank'):
 ii=q/f'rank07.{mode}.ids';ll=q/f'rank07.{mode}.lean.log';ee=q/f'rank07.{mode}.exit'
 a=set(ids(ii));assert not covered&a and a<=set(full);covered|=a
 m=re.search(r'(?:flag|hybrid)-only: (\d+) selected rows of (\d+) exact original rows, (\d+) donor records, all (?:noFlagBand|hybridBand) true',ll.read_text())
 assert m and int(m[1])==len(a) and int(m[2])==len(full) and ee.read_text().strip()=='0 0'
 parts2.append(dict(mode=mode,rows=len(a),donors=int(m[3]),ids_sha256=digest(ii),log_sha256=digest(ll),exit_sha256=digest(ee)))
for partsn in (16,32,64,128):
 f=q/f'rank07.repair{partsn}';ii=Path(str(f)+'.ids')
 if not ii.exists() or not ii.stat().st_size:continue
 tt=Path(str(f)+'.trace');ll=Path(str(f)+'.lean.log');a=set(ids(ii))
 assert not covered&a and a<=set(full);covered|=a
 t=[int(l.split()[1]) for l in tt.open() if l.startswith('R ')];assert t==sorted(a)
 c=counts(ll);assert c[0]==len(a)
 parts2.append(dict(mode=f'long-hybrid-{partsn}',rows=len(a),boxes=c[1],donors=c[2],ids_sha256=digest(ii),trace_sha256=digest(tt),log_sha256=digest(ll)))
assert covered==set(full)
print(json.dumps(dict(scope='whole rank7 geometry and exact selected local safe cover; not global interval',source_ids_sha256=source_sha,second_trace_sha256=digest(source2),second_raw_sha256=raw2,all_original_raw_sha256=raw_all,geometry=dict(zip(['rows','boxes','donors','leaves','splits'],total)),geometry_partitions=parts,safe_partition=parts2,unresolved=0),indent=2))
