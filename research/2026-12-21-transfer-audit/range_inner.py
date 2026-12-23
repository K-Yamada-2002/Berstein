"""Exact parameter-uniform interior of the finite cylinder hulls (not the fractal sums)."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import sys
sys.path.insert(0,"research/2026-12-21-transfer")
from check import levels
from chart import cf_outer,digits
Q=10**15
r_unit=10**22
r_low=isqrt(2*r_unit*r_unit)-r_unit
perturb=int(sys.argv[2]) if len(sys.argv)>2 else 10**8
r_vals=(F(r_low-perturb,r_unit),F(r_low+1+perturb,r_unit))
bans=levels.words("cp35") if len(sys.argv)<4 else __import__("json").loads(Path(sys.argv[3]).read_text())["bans"]
lang=levels.Language([1,2,3],map(digits,bans))
hub=lang.scan([2]*max(map(len,bans)))
def ratio(a,b,r,x):
    return (x-a)*(1+r*b)/((b-a)*(1+r*x))
def hull(lo,hi):
    out=[ratio(a,b,r,x) for a,b in product(m,M) for r in r_vals for x in (lo,hi)]
    return min(out)*Q//1, -(-max(out)*Q//1)
from itertools import product
ends={s:tuple(lang.extremal_tail(s,v).outer(54) for v in (True,False)) for s in lang.states}
m,M=ends[hub]
assert m[0]<m[1]<M[0]<M[1]
def image(Z,x):
  a,b,c,d=Z
  return (a*x+b)/(c*x+d)
def normalize(Z,s):
    L,R=ends[s]
    if not len_dummy(Z):L,R=R[::-1],L[::-1]
    a=hull(*sorted(image(Z,x) for x in L))
    b=hull(*sorted(image(Z,x) for x in R))
    return a,b
def len_dummy(Z):
    a,b,c,d=Z
    return a*d-b*c>0
def generate(target):
    todo=[((1,0,0,1),hub,0)]
    n=0
    max_depth=0
    rows=[]
    while todo:
      z,s,k=todo.pop()
      a,b=normalize(z,s)
      if b[1]-a[0]<=Q//target:
        if a[1]+1<b[0]-1: rows.append((a[1]+1,b[0]-1))
        max_depth=max(max_depth,k)
        continue
      x,y,u,v=z
      n+=1
      for d in lang.allowed_digits(s):
        todo.append(((y,x+d*y,v,u+d*v),lang.step(s,d),k+1))
    print('#',target,len(rows),n,max_depth,Q)
    for a,b in sorted(rows):print(a,b)
generate(int(sys.argv[1]))
