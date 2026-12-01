"""Generate selective background blockers; rerun independent guard on any chosen list."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
import json,sys
bans=sys.argv[1].split(','); lim=Q(sys.argv[2]); N=int(sys.argv[3]); J=Q(5,19),Q(19,24)
def legal(s):return all(w not in s for w in bans)
@cache
def iv(s):
 if not s:return J
 a,b=iv(s[1:]);d=int(s[0]);return 1/(d+b),1/(d+a)
def rec(a,b):
 x,y=iv(a);u,v=iv(b)
 if 3+y+v<=lim:return
 if len(a)==N==len(b):
  return (a[::-1]+"3"+b),str(3+x+u),str(3+y+v)
 return
def solve():
 todo=[('','')];count=0;live=[]
 while todo:
  a,b=todo.pop();count+=1
  x,y=iv(a);u,v=iv(b)
  if 3+y+v<=lim:continue
  if len(a)==N==len(b):live.append((a[::-1]+"3"+b,str(3+x+u),str(3+y+v)));continue
  if len(a)<N and (len(b)==N or y-x>=v-u):pairs=((a+d,b)for d in '123')
  else:pairs=((a,b+d)for d in '123')
  todo.extend((p,q)for p,q in pairs if legal(p[::-1]+'3'+q))
 return count,sorted(live)
n,ww=solve()
assert {w for w,*_ in ww}=={w[::-1] for w,*_ in ww}
print(json.dumps(dict(radius=N,cap=str(lim),visits=n,count=len(ww),survivors=ww),indent=2))
