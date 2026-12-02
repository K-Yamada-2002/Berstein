"""Enumerate reversal groups by inclusion, at a rational target guard."""
import sys,json
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
from functools import cache
baseline="131,32312,21323,31322,22313,31323,32313,313211,112313,313212,212313,33132,23133".split(',')
groups=sorted({tuple(sorted({w,w[::-1]}))for w in baseline},key=lambda g:(len(g[0]),g))
code=Path(__file__).with_name("guard-fast.py").read_text().split('for p,q in ROOTS:print')[0]
cap=F(sys.argv[1]);out=[]
for k in range(1,len(groups)+1):
 for comb in combinations(groups,k):
  bs=tuple(sorted(w for u in comb for w in u))
  # Bounds are monotone in added bans; retain only inclusion-minimal passes.
  if any(set(x["bans"])<=set(bs)for x in out):continue
  # Memoization in guard-fast is local to a trial's fresh namespace.
  old=sys.argv;sys.argv=[old[0],','.join(bs),'11/11'];where={}
  exec(compile(code,'guard-fast.py','exec'),where)
  sys.argv=old
  ex=where['cutmodel']('11','11')
  upper=max(3+where['boxed'](p)[1]+where['boxed'](q)[1]for _,p,q in ex)
  if upper<=cap:
    x=dict(bans=bs,groups=k,display=float(upper),bound=str(upper),states=len(where['live']))
    out.append(x);print(json.dumps(x),flush=True)
print(json.dumps(dict(goal=str(cap),passes=len(out),groups=groups)),flush=True)
