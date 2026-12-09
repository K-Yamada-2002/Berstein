"""Rank possible guard cuts by exact cap and loss of actual sampled points (not proof of closure)."""
import importlib.util,json,sys,time
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
s=importlib.util.spec_from_file_location('marked',Path(__file__).with_name('marked-exact-envelope.py'))
g=importlib.util.module_from_spec(s);s.loader.exec_module(g)
B=Path('b19.bans').read_text().strip().split(',')
P,Q='11133','12132'
def factors(w,n):
 return {w[i:i+k]for k in range(2,n+1)for i in range(len(w)-k+1)}
def arm(u,n=60):
 x,y=u;return (x+y*(1+n//len(y)))[:n]
def dec(x,n=18):
 x=F(x);q=-(-x.numerator*10**n//x.denominator);return f'{q//10**n}.{q%10**n:0{n}d}'
# The exact independent net verifies each point; this stage just ranks cuts by observed lexicographic membership.
def ns(w):
 for j,d in enumerate(w):
  if d!='3':continue
  l,r=w[:j][::-1]+'2'*20,w[j+1:]+'2'*20
  if l.startswith(P)and r.startswith(Q):return l,r
  if r.startswith(P)and l.startswith(Q):return r,l
for BASE,bn in ((B,'B19'),(B[:-1],'B19-minus-last')):
 root=g.endpoints(g.graph(BASE,P,Q),50)
 cuts=set.union(*[factors(arm(z['left'])[::-1]+'3'+arm(z['right']),12)for z in root['critical']])
 cuts=[c for c in cuts if not any(b in c for b in BASE)and c not in P and c not in Q]
 eligible=Counter()
 total=0
 for row in open('broad-frontier.tsv'):
  _,w=row.split();p=ns(w)
  if not p or any(any(b in u for u in p)for b in BASE):continue
  total+=1
  eligible.update(factors(p[0],12)|factors(p[1],12))
 res=[]
 for c in sorted(cuts):
  if eligible[c]>=total//4:continue
  try:
   ans=g.endpoints(g.graph(BASE+[c],P,Q),50)
  except AssertionError:continue
  if F(ans['upper'])>=F(root['lower']):continue
  q=dict(base=bn,word=c,loss=eligible[c],total=total,states=ans['states'],ceil=dec(ans['upper']),rays=[[t['left'],t['right']]for t in ans['critical']])
  res.append(q)
 for q in sorted(res,key=lambda row:(row['ceil'],row['loss'],len(row['word']))):print(json.dumps(q),flush=True)
