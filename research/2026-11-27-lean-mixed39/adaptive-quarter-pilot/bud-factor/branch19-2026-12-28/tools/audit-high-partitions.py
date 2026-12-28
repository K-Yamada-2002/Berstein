"""Join every exact original accepted row to strict, bank, regenerated,
or pending partition. No certificate count can replace ID identity."""
from pathlib import Path
import hashlib,json,re
p=Path(__file__).resolve().parent
base=p/'../restored/data19'
receipts=p/'../lean28/research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/branch19-2026-12-26/receipts'
def ids(path):
 a=[int(x) for x in path.read_text().splitlines()];assert a==sorted(set(a));return a
def sha(path):
 h=hashlib.sha256()
 with path.open('rb') as f:
  for block in iter(lambda:f.read(1<<20),b''):h.update(block)
 return h.hexdigest()
def rows_log(path,label):
 s=path.read_text()
 m=re.search(label+r'.*?\{ rows := (\d+), boxes := (\d+), donors := (\d+), leaves := (\d+), splits := (\d+) \}',s)
 assert m,(path,s[-300:]);return list(map(int,m.groups()))
def verify_ids_bytes(path, trace):
 wanted=ids(path);got=[]
 with trace.open('rb')as f:
  for l in f:
   if l.startswith(b'R '):got.append(int(l.split()[1]))
 assert got==wanted,(path,trace,len(got),len(wanted))
 return set(wanted)
def record_hashes(trace):
 records={};cur=None
 with trace.open('rb') as f:
  for l in f:
   if l.startswith(b'R '):
    if cur is not None:records[cur]=h.hexdigest()
    cur=int(l.split()[1]);assert cur not in records
    h=hashlib.sha256()
   assert cur is not None
   h.update(l)
 if cur is not None:records[cur]=h.hexdigest()
 return records
manifest={l.split()[1]:l.split()[0] for l in (receipts/'data-SHA256SUMS').read_text().splitlines()}
out=[]
for r in range(10,20):
 n=f'{r:02}';h=p/'high'/f'rank{n}'
 original=base/f'rank{n}-full.ids';trace=base/f'rank{n}-full.trace';log=receipts/f'rank{n}-full-lean.log'
 if not original.exists():original=base/f'rank{n}.ids';trace=base/f'rank{n}.trace';log=receipts/f'rank{n}-lean-at.log'
 full=verify_ids_bytes(original,trace)
 assert sha(original)==manifest['data19/'+original.name] and sha(trace)==manifest['data19/'+trace.name]
 old_records=record_hashes(trace)
 # old geometry is accepted on identical original trace (archived log)
 old=rows_log(log,rf'rank {r} (?:full-cached|full|selected-cached|selected)')
 assert old[0]==len(full),(r,old,len(full))
 entries=[];seen=set()
 for mode in ('clear','bank'):
  q=Path(str(h)+f'.{mode}')
  ii=Path(str(q)+'.ids')
  if not ii.stat().st_size:continue
  tt=Path(str(q)+'.trace');ll=Path(str(q)+'.lean.log')
  sel=verify_ids_bytes(ii,tt)
  assert record_hashes(tt)=={i:old_records[i] for i in sel}
  text=ll.read_text()
  m=re.search(r'(?:flag|hybrid)-only: (\d+) selected rows of (\d+) exact original rows, (\d+) donor records, all (?:noFlagBand|hybridBand) true',text);assert m
  assert int(m[1])==int(m[2])==len(sel)
  assert not seen&sel and sel<=full
  seen|=sel
  entries.append(dict(mode=mode,rows=len(sel),donors=int(m[3]),ids_sha256=sha(ii),trace_sha256=sha(tt),log_sha256=sha(ll)))
 for parts in (16,32,64,128):
  q=Path(str(h)+'.repaired'+('' if parts==16 else str(parts)));ii=Path(str(q)+'.ids')
  if not ii.exists() or not ii.stat().st_size:continue
  tt=Path(str(q)+'.trace');ll=Path(str(q)+'.lean.log')
  sel=verify_ids_bytes(ii,tt)
  c=rows_log(ll,rf'long hybrid rank {r} selected:')
  assert c[0]==len(sel) and not seen&sel and sel<=full
  seen|=sel
  entries.append(dict(mode=f'long-hybrid-{parts}',rows=c[0],boxes=c[1],donors=c[2],ids_sha256=sha(ii),trace_sha256=sha(tt),log_sha256=sha(ll)))
 pending=sorted(full-seen)
 Path(str(h)+'.remaining.ids').write_text(''.join(f'{i}\n'for i in pending))
 out.append(dict(rank=r,original_rows=len(full),original_ids_sha256=sha(original),original_trace_sha256=sha(trace),original_geometry_log_sha256=sha(log),accepted=len(seen),pending=pending,parts=entries))
print(json.dumps(dict(scope='exact selected local covers; not global interval',layers=out,total_rows=sum(x['original_rows'] for x in out),accepted=sum(x['accepted'] for x in out),pending=sum(len(x['pending']) for x in out)),indent=2))
