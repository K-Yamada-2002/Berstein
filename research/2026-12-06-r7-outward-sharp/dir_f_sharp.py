"""Exact bulk floor for the released single outward blocker, using both
exception receipts and two quadratic products at each candidate."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
import json,sys
def load(p):return json.loads(Path(p).read_text())
F0=load(sys.argv[1]);D0=load(sys.argv[2]); B=F0['bans'];V=[b[::-1]for b in B]
assert F(F0['threshold'])==F(D0['threshold'])
assert F0['radius']==D0['radius']==18
assert F0['bulk']['unresolved_count']==len(D0['bulk']['exceptional'])==2
assert F0['root']==D0['root']==['11133','12132']
assert all(r['passed']for r in F0['near']) and all(not r.get('exceptional') for r in D0['near'])
pairs=[w[:2]for w in F0['bulk']['unresolved']];assert sorted(pairs)==sorted(D0['bulk']['exceptional'])
def legal(w,W):return all(v not in w for v in W)
def greedy(prefix,W):
 P=sorted({w[:k]for w in W for k in range(len(w))if legal(w[:k],W)},key=lambda s:(-len(s),s))
 ctx=lambda w:next(s for s in P if w.endswith(s))
 G={s:{d:ctx(s+d)for d in '123'if legal(s+d,W)} for s in P}
 assert all(G.values())
 s=ctx('3'+prefix);w=prefix;seen={}
 while(s,len(w)%2)not in seen:
  seen[s,len(w)%2]=len(w)
  d=(max if len(w)%2 else min)(G[s]);w+=d;s=G[s][d]
 k=seen[s,len(w)%2];return w[:k],w[k:]
def mat(w):
 a,b,c,d=1,0,0,1
 for x in map(int,w):a,b,c,d=b,a+x*b,d,c+x*d
 return a,b,c,d
def bracket(c):
 p,s=c;a,b,u,v=mat(s);z=10**70;r=(a-v)**2+4*b*u;q=isqrt(r*z*z)
 l,h=F((a-v)*z+q,2*u*z),F((a-v)*z+q+1,2*u*z)
 a,b,u,v=mat(p);return sorted((a*x+b)/(u*x+v)for x in (l,h))
out=[]
for p,q in pairs:
 assert legal(p[::-1]+'3'+q,B)
 a,b=greedy(p,V),greedy(q,B)
 for f,g in (a,b):
  w=f+g*5;assert '33' not in w and '23121' not in w
 x,y=bracket(a),bracket(b);lo,hi=3+x[0]+y[0],3+x[1]+y[1]
 out.append(dict(left=a,right=b,lo=str(lo),hi=str(hi),prefix=[p,q],approx=float(lo)))
out.sort(key=lambda row:F(row['lo']))
r,s=out
assert F(r['hi'])<F(s['lo'])
assert F('4.3734767033560412904')<F(s['lo'])<F(s['hi'])<F('4.3734767033560412905')
print(json.dumps(dict(checked=True,radius=18,root=F0['root'],exhaustive_exceptions=out,cap_expression='1345911311/615483554-sqrt(10)/446326+6*sqrt(252590)/1379',
 cap_decimal_bracket=['4.3734767033560412904','4.3734767033560412905'],proof_scope='sharp uniform guard for the #51 rooted language'),indent=2))
