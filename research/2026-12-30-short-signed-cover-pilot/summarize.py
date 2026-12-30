from pathlib import Path
import json,re,hashlib
res=[]
for p in sorted(Path('.').glob('*.mask')):
 with p.open('rb') as f:
  A,Q,Z,q= f.readline().decode().split();A,Q,Z=int(A),int(Q),int(Z)
  data=f.read()
 assert len(data)==2*A*A*Q*Z and not any(data)
 raw=p.with_suffix('.log').read_text()
 rounds=[tuple(map(int,x))for x in re.findall(r'^(\d+) remain (\d+) drop (\d+)',raw,re.M)]
 assert rounds[-1][1]==0 and rounds[0][1]+rounds[0][2]==len(data) and all(a[1]==b[1]+b[2]for a,b in zip(rounds,rounds[1:]))
 real=re.search(r'real\s+(\S+)',raw).group(1);user=re.search(r'user\s+(\S+)',raw).group(1)
 res.append(dict(name=p.stem,states=A,ratio_bins=Q,height_bins=Z,ratio_floor=q,initial=len(data),rounds=len(rounds),retained=[a[1]for a in rounds],sha256=hashlib.sha256(p.read_bytes()).hexdigest(),wall=real,user=user))
print(json.dumps(res,indent=2))
