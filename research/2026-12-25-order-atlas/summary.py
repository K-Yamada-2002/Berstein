from pathlib import Path
from collections import Counter
import json,sys
D,O=map(Path,sys.argv[1:3]);s=(O/'probe.txt').read_text().splitlines();proj={int(a):list(map(int,b.split()))for a,b in (l.split('\t')for l in (D/'projection.txt').read_text().splitlines())};i=0;records=[];donor=[];wins=Counter();sizes=Counter();strict=0;targets=[]
while i<len(s):
 z=list(map(int,s[i].split()));i+=1;assert len(z)==24
 row,a,b,best,*data=z;data=[data[j:j+5]for j in range(0,20,5)];assert len(data)==4
 assert all(r[0] for r in data) and best==min(range(4),key=lambda o:(data[o][1],o))
 targets.append([row,a,b]);wins[best]+=1
 for o,r in enumerate(data):sizes[o]+=r[1]
 strict+=data[best][1]<data[0][1]
 for o in (0,best):
  h=s[i].split();donor.append(s[i]);i+=1;assert h[0]=='D' and list(map(int,h[1:5]))==[o,row,a,b];n=int(h[-1]);assert n==data[o][2]
  vol=0;prev=(-1,-1)
  for j in range(n):
   q,l,u=map(int,s[i].split());donor.append(s[i]);i+=1
   assert q in proj and prev<(q,l) and (prev[0]!=q or prev[1]<l)
   v=proj[q];assert any(x<=l<u<=y for x,y in zip(v[::2],v[1::2]));vol+=u-l;prev=(q,u)
  assert vol==data[o][1]
  records.append([o,row,a,b,vol,n])
assert targets==[list(map(int,l.split()))for l in (D/'order-targets').read_text().splitlines()] and len(targets)==128
(O/'donors.txt').write_text('\n'.join(donor)+'\n')
if (O/'audit.txt').exists():
 lines=[list(map(int,l.split()))for l in (O/'audit.txt').read_text().splitlines()]
 assert len(lines)==len(records)==256
 for rec,z in zip(records,lines):assert z[:4]==rec[:4] and z[4]==1 and z[5:7]==rec[4:]
print(json.dumps(dict(targets=len(targets),all_four_accept=True,strict_improvements=strict,baseline=sizes[0],best=sum(z[4]for z in records[1::2]),order_wins=dict(sorted(wins.items())),order_volume=dict(sorted(sizes.items())),independent_projected_checks=256 if (O/'audit.txt').exists() else None),indent=2))
