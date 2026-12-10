"""Join all receipts with no skipped faces or missing bins."""
from pathlib import Path
import argparse,hashlib,json,re
from fractions import Fraction as Q
p=argparse.ArgumentParser();p.add_argument('receipts');p.add_argument('extra');p.add_argument('prefix');p.add_argument('--mesh',type=int,required=True);p.add_argument('--local-range',type=int,nargs=2);p.add_argument('--block',type=int,default=80_000)
a=p.parse_args()
D=10**15; L=4100000000000000; H=4373473241262008; G=4373473241262009
if a.local_range:L,H=a.local_range;G=H
W=a.mesh*a.block;n=0;bound=0;previous=0
uniq=set();h=[];N=0;last=0
for i,x in enumerate(range(L,H,W)):
 y=min(H,x+W); k=(y-x+a.mesh-1)//a.mesh;s=(y-x+k-1)//k;m=(y-x+s-1)//s
 path=Path(a.receipts)/f'{i:04}.json'
 j=json.loads(path.read_text())
 assert j['i']==i
 assert (Q(j['start'])*D,Q(j['end'])*D)==(x,y)
 assert (j['bins'],j['count'])==(k,m)
 assert re.fullmatch('[0-9a-f]{64}',j['sha256'])
 assert 'missing' not in j
 assert f'independent-dyadic filled {m} bins with step {s}/{D}'in j['audit'].splitlines()
 sig=f'exact-rational filled {m} bins with step {s}/{D}'
 if sig not in j['audit'].splitlines():
  J=json.loads((Path(a.extra)/path.name).read_text())
  assert J['i']==i and J['range']==[j['start'],j['end']] and J['sha256']==j['sha256'] and J['second_audit']==sig
 h.append(f'{i:04}\t{j["sha256"]}\n');uniq.add(path.name)
 n+=m;N+=1
 if m>1:bound=max(bound,min(2*s,y-x))
 last=y-x-(m-1)*s
 bound=max(bound,previous+s,s,last);previous=last
assert set(x.name for x in Path(a.receipts).glob('*.json'))==uniq
bound=max(bound,last+G-H)
groups=[]
for i in range(0,N,80):
 j=min(i+80,N)
 groups.append(dict(shard_begin=i,shard_end_exclusive=j,sha256=hashlib.sha256(''.join(h[i:j]).encode()).hexdigest()))
result=dict(scale=D,begin=L,end=H,join_ceiling_or_window_end=G,mesh=a.mesh,shard_bins=a.block,shards=N,witnesses=n,
            adjacent_bins_inequality='strict',possible_gap_width_strictly_less_than=bound,
            ordered_witness_manifest_sha256=hashlib.sha256(''.join(h).encode()).hexdigest(),
            manifest_group_size=80,groups=groups)
Path(a.prefix+'.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items()if k!='groups'}))
