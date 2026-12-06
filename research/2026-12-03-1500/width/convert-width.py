#!/usr/bin/env python3
"""Transport selector geometry from anchor derivative to physical width.
Inputs keep their tail enclosures. Output constants are deliberately disabled.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json,sys
stem,out=sys.argv[1:3];V=1<<48
p=Path(stem+'.dat').read_text().splitlines()
z=p[0].split()
assert z[0]=='FREIMAN_DYADIC_GRAPH_V1'
N,E,L,H,T,P,G=map(int,z[1:])
q=lambda l:tuple(F(x,V) for x in map(int,l.split()))
lo=lambda x:min(x);hi=lambda x:max(x)
def mul(a,b):
 vals=[x*y for x,y in product(a,b)]
 return min(vals),max(vals)
def ratio(a,b):
 assert b[0]>0
 return mul(a,(1/b[1],1/b[0]))
def sub(a,b):return a[0]-b[1],a[1]-b[0]
def cover(u,v,s):
 val=[(1+p*x)/(1+p*y) for p,x,y in product(s,u,v)]
 return min(val),max(val)
def export(a):
 u,v=a
 return u.numerator*V//u.denominator, -((-v.numerator*V)//v.denominator)
j=1+T+P+H-L+2
rows=[]
for n in range(N):
 _old=q(p[j]);s=p[j+1].split();pr=int(s[0]);r=tuple(F(x,V) for x in map(int,s[1:3]));anchor,num=map(int,s[3:])
 j+=2
 tails=[q(w) for w in p[j:j+num]];base=j+num
 parent=list(map(int,p[base].split()))
 assert parent[0]==n and parent[-2]==anchor
 lo,hi=(parent[-1],parent[-2]) if pr else (parent[-2],parent[-1])
 w=sub(tails[hi],tails[lo]);assert w[0]>0
 p[j-2]=' '.join(map(str,export(w)))
 for e in range(E):
  v=list(map(int,p[base+e].split()))
  if v[0]<0:continue
  x,y=(v[-1],v[-2]) if pr else (v[-2],v[-1])
  if x==lo and y==hi: shrink=(F(1),F(1))
  else:
   g=ratio(sub(tails[y],tails[x]),w)
   assert g[0]>0
   def factor(a,b):return (F(1),F(1)) if a==b else cover(tails[a],tails[b],r)
   A=mul(factor(lo,x),factor(hi,y));B=mul(factor(lo,y),factor(hi,x))
   shrink=mul(g,(max(A[0],B[0]),min(A[1],B[1])))
  v[2]=0;v[3:5]=export(shrink)
  p[base+e]=' '.join(map(str,v))
 j=base+E
assert j==len(p)
z=json.loads(Path(stem+'.json').read_text());z['normalization']='physical cylinder width'
Path(out+'.dat').write_text('\n'.join(p)+'\n');Path(out+'.json').write_text(json.dumps(z,indent=2)+'\n')
