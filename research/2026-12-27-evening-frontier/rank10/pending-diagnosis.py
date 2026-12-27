"""Reconstruct still-unresolved cells after completed phases; compare
candidate flag identities. No inference of accepted tests under changed flags."""
from pathlib import Path
from collections import defaultdict,Counter
import json
def flags(p):return sorted([tuple(x.split())for x in Path(p).read_text().splitlines()[1:]],key=lambda x:int(x[0]))
old=flags('rank10/length10.flags.txt');failed=set()
for p in Path('rank10/len10-partial').glob('part*.json'):
 x=json.load(open(p))
 if x.get('partial'):failed.update(x['failed'])
assert len(failed)==8163
pending=defaultdict(list);done=set();phases={}
for kind in ('prefix','suffix'):
 ids=[int(x)for x in Path(f'nightwork/phase-{kind}.ids').read_text().splitlines()]
 assert set(ids)<=failed and not set(ids)&done;done.update(ids)
 q=defaultdict(list)
 for i in ids:
  f=old[i];q[tuple(map(int,f[:2]))].append(f)
 p=Path('nightwork/phase-'+kind);comp=[]
 for path in sorted(p.glob('phase[1-6].json')):
  x=json.load(open(path));assert x['input_cells']==len(q)
  for r,z,*fs in x['verified']:
   key=r,z;oldf=q[key];expected=[(int(a[2]),int(a[3]),'' if a[5]=='-'else a[5][int(a[3]):])for a in oldf]
   assert Counter(map(tuple,fs))==Counter(expected);del q[key]
  assert len(q)==x['remaining'];comp.append(x['phase'])
 phases[kind]=comp
 assert not set(q)&set(pending);pending.update(q)
assert done==failed
words=Counter((f[4],f[5])for v in pending.values()for f in v)
cellswords=Counter((i,w)for v in pending.values()for i,w in {(f[4],f[5])for f in v})
only=Counter(next(iter({(f[4],f[5])for f in v}))for v in pending.values()if len({(f[4],f[5])for f in v})==1)
oldset=set(old)
def changes(p):
 newset=set(flags(p));newcells=Counter(tuple(map(int,f[:2]))for f in newset-oldset)
 removed=0;empty=0;empty_no_new=0
 for key,v in pending.items():
  live=[f for f in v if f in newset];removed+=len(v)-len(live)
  if not live:empty+=1;empty_no_new+=not newcells[key]
 return {'removed_old_pending_flags':removed,'cells_with_all_old_pending_flags_removed':empty,'such_cells_with_no_newly_added_flags':empty_no_new,'new_flags_at_old_pending_cells':sum(newcells[k]for k in pending)}
res={'completed_phases':phases,'unresolved_cells_after_completed_phases':len(pending),'unresolved_flags':sum(map(len,pending.values())),'flags_by_word':[[i,w,n]for(i,w),n in words.most_common()],'cells_by_word':[[i,w,n]for(i,w),n in cellswords.most_common()],'cells_with_only_this_word':[[i,w,n]for(i,w),n in only.most_common()],'alternative_third_word':changes('nightwork/guard-alternative/flags.txt'),'mixed_second_word':changes('nightwork/mixed-duty-pilot/flags.txt'),'scope':'identity changes only, never a reuse of proof acceptance across changed guards'}
print(json.dumps(res,indent=2))
