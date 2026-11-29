from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import os
import json,subprocess
R=Path(os.environ.get('BERSTEIN_OLD_SRC','../../2026-11-28-evening-lower-charts/src'))
J=[json.loads(l) for l in Path('shortlist.log').read_text().splitlines()]
rows=next(x for x in J if x['uniform_parts'])
bans=set(rows['bans'])
assert bans=={x[::-1] for x in bans}
def goes(word,d): return not any(w in word[-2:]+d for w in bans)
def period(word,minimize):
 p=len(word)%2^minimize;s=word[-2:];extra=[];seen={}
 while (s,p) not in seen:
  seen[s,p]=len(extra)
  j=next(j for j in ('321' if p else '123') if goes(s,j))
  extra.append(j);s=(s+j)[-2:];p^=1
 k=seen[s,p];return word+''.join(extra[:k]),''.join(extra[k:])
def legal(word):return not any(b in word for b in bans)
def separator(p,q):
 # A path from these actual outward terminal contexts, allowing padding.
 z=p[-2:]+'222'+q[-2:][::-1]
 if legal(z):return '222'
 for na,nb in product(range(3),repeat=2):
  for a in product('123',repeat=na):
   for b in product('123',repeat=nb):
    u=''.join(a)+'222'+''.join(b)[::-1]
    if legal(p[-2:]+u+q[-2:][::-1]):return u
 raise ValueError((p,q))
for w in [rows['central'],*rows['uniform_parts']]:
 a,b=w['arms']
 g=subprocess.run(['python',str(R/'guard-finite.py'),','.join(sorted(bans)),'18','206411/50000',a+'/'+b],capture_output=True,text=True)
 if g.returncode:
  print(json.dumps(dict(j=w,passed_M=False,error=g.stderr.splitlines()[-1])));continue
 uv,vv=period(a,w['which']=='lower'),period(b,w['which']=='lower')
 u,v=(''.join(z) for z in (uv,vv))
 j=dict(j=w,passed_M=True,period_a=uv,period_b=vv,separator=separator(v,u),guard=json.loads(g.stdout))
 print(json.dumps(j),flush=True)
