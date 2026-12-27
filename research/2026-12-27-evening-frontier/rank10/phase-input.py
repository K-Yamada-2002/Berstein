from pathlib import Path
import json,sys,hashlib
p=Path('rank10');a,b=map(int,sys.argv[1:3]);prefix=Path(sys.argv[3])
data=(p/'length10.flags.txt').read_text().splitlines()[1:]
jobs=sorted([tuple(x.split())for x in data],key=lambda x:int(x[0])) # stable order within row
assert len(jobs)==416633
assert 0<=a<b<=len(jobs)
rows=[int(x[0])for x in jobs]
lo=0 if a==0 else rows[a-1]+1;hi=rows[b] if b<len(rows) else 42*42*419*2
if len(sys.argv)==6:
 lo,hi=map(int,sys.argv[4:6]);assert 0<=lo<hi<=42*42*419*2
 assert (a==0 or rows[a-1]<lo) and (b==len(rows) or rows[b]>=hi)
# Require exact contiguous first-inverse receipts for a..b, even when the
# requested prefix ends in the middle of a physical row: exclude that row.
records=[]
for path in (p/'len10-partial').glob('part*.json'):
 x=json.load(open(path))
 if 'range_start' not in x:continue
 s,t=x['range_start'],x['range_end']
 if s>=a and t<=b:
  assert x['flags']==len(jobs) and x['partial'] and sorted(set(x['failed']))==x['failed'] and all(s<=i<t for i in x['failed'])
  records.append((s,t,path,x))
records.sort();end=a;allfailed=[]
for s,t,path,x in records:
 assert s==end,(s,end,path);end=t;allfailed.extend(x['failed'])
assert end==b,(end,b)
chosen=[i for i in allfailed if lo<=rows[i]<hi]
prefix.with_suffix('.ids').write_text(''.join(f'{i}\n'for i in chosen))
res=dict(start=a,end=b,first_row=lo,end_row=hi,first_refused=len(allfailed),retained=len(chosen),cells=len({(rows[i],int(jobs[i][1]))for i in chosen}),flag_sha=hashlib.sha256((p/'length10.flags.txt').read_bytes()).hexdigest(),receipt_sha={x[2].name:hashlib.sha256(x[2].read_bytes()).hexdigest()for x in records})
prefix.with_suffix('.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res))
