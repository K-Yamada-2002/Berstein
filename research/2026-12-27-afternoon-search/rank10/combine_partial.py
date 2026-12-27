"""Check exact coverage of partial inverse-pass receipts. Only write a
full binary receipt if intervals partition every ordered flag, once."""
from pathlib import Path
from hashlib import sha256
import json,struct
def hash(p):return sha256(Path(p).read_bytes()).hexdigest()
files=[Path('part0.json')]+sorted(Path('.').glob('part-[0-9]*-[0-9]*.json'))
records=[]
for p in files:
 x=json.load(open(p));a,b=x['range_start'],x['range_end'];assert x['partial'] and 0<=a<b<=416633 and x['flags']==416633 and x['prefixes']==16
 f=x['failed'];assert f==sorted(set(f))and len(f)==x['refused'] and all(a<=i<b for i in f)
 for k in ('pairs','ratios','bins','requests','boxes','visits'):assert isinstance(x[k],int)and x[k]>=0
 records.append((a,b,p,x))
records.sort(key=lambda z:z[0]);end=0;fc=[];s={k:0 for k in ('pairs','ratios','bins','requests','boxes','visits')};pins={}
for a,b,p,x in records:
 assert a==end,(a,end,p);end=b;fc.extend(x['failed'])
 for k in s:s[k]+=x[k]
 pins[p.name]=hash(p)
res=dict(flags=416633,prefixes=16,checked=end,remaining=416633-end,refused=len(fc),accepted=end-len(fc),counters=s,receipt_sha256s=pins,
 input_sha256s={p.name:hash(p)for p in [Path('../length10.flags.txt'),Path('../local-partial'),Path('../state/chart'),Path('../state/rows'),Path('../state/bres'),Path('../state/lowres')]})
assert res['input_sha256s']['length10.flags.txt']=='ab10df06d951990e84c8f4a73c1aa8da7c4b5aae3d24779ce30dcd1156cdacea'
if end==416633:
 assert fc==sorted(set(fc))
 b=struct.pack('<2i6qi',416633,16,*s.values(),len(fc))+struct.pack('<'+'i'*len(fc),*fc)
 Path('first-complete.bin').write_bytes(b)
 res['first_complete_sha256']=hash('first-complete.bin')
Path('combined-progress.json').write_text(json.dumps(res,indent=2)+'\n')
print(json.dumps({k:v for k,v in res.items()if k not in ('receipt_sha256s','input_sha256s')},indent=2))
