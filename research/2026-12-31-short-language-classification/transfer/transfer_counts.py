'''Conditional extension of the already verified stable-band rational transfer
for a lower-height irreducible reversal-symmetric background. Counts only;
H is not established. Read pinned old rational-table input.
'''
from fractions import Fraction as F
from collections import deque
from pathlib import Path
import gzip,json,hashlib,sys
p=Path(sys.argv[1]if len(sys.argv)>1 else '../berstein31/research/2026-12-14-balanced-rational/pairs.txt.gz')
b=p.read_bytes();lines=gzip.decompress(b).decode().splitlines();qs={F(w.split()[0])for w in lines};assert len(qs)==6184
assert qs=={F(a,n)for n in range(1,221)for a in range((41*n+9)//10,452*n//100+1)if F(a,n).denominator==n}
end=F('4.311350055452570359');marg=F(1,100000)
X=[]
for T,m in [('4.2',30423614405698866581847823882244),('4.25',10141204802047196157900572596228)]:
 v=next(x for x in json.load(open(f'refined-all-5-{T}.json'))['final']if x['mask']==m);dp=next(x for x in json.load(open(f'independent-cap-5-{T}.json'))if x['mask']==m);cap=F(dp['upper']);A=set(v['edges']);S={w[:-1]for w in A};K=4;hub='2'*K;assert all(w in A for w in (''.join(x)for x in __import__('itertools').product('12',repeat=5)))
 E={s:[(s+d)[1:] for d in '123'if s+d in A]for s in S};R={s:[]for s in S}
 for s,W in E.items():
  for t in W:R[t].append(s)
 def degrees(G):
  todo=[hub];dist={hub:0}
  for s in todo:
   for t in G[s]:
    if t not in dist:dist[t]=dist[s]+1;todo.append(t)
  assert len(dist)==len(S);return max(dist.values())
 good=sorted(q for q in qs if q>cap+marg);left=[q for q in good if q<end]
 X.append(dict(T=T,mask=m,cap_upper=str(cap),states=len(S),to_hub=degrees(R),from_hub=degrees(E),n=len(good),before_current_left=len(left),first=str(good[0]),last_before_left=str(left[-1]),q_guard_margin=str(marg)))
print(json.dumps(dict(input_sha256=hashlib.sha256(b).hexdigest(),counts=X),indent=2))
