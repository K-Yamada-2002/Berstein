"""Bind a physical root to outward dyadic graph data; exact fractions."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from pathlib import Path
import json,sys
D=2**48
def read(name):
 m=json.loads(Path(name+'.json').read_text())
 b=iter(map(int,Path(name+'.dat').read_text().split()[1:]))
 ns,ne,lo,hi,nt,nj,root=(next(b) for _ in range(7))
 assert ns==len(m['geometry']) and ne==len(m['ext'])
 def iv():return Q(next(b),D),Q(next(b),D)
 bands=[iv() for _ in range(nt)]
 for _ in range(3*nj):next(b)
 powB=[iv() for _ in range(hi-lo+2)]
 rows=[]
 for i in range(ns):
  _=iv()
  parity=next(b);shape=iv();anchor=next(b);n=next(b)
  tails=[iv() for _ in range(n)]
  assert next(b)>=0
  for _ in range(8):next(b)
  a,c=next(b),next(b)
  assert a==anchor or "anchor_overrides" in m
  rows.append((shape,tails[a],tails[c]))
  for _ in range(ne-1):
   if next(b)>=0:
    for _ in range(10):next(b)
 assert next(b,None) is None
 return m,lo,hi,bands,powB,rows
@cache
def cfmat(w):
 a,b,c,d=1,0,0,1
 for v in map(int,w):a,b,c,d=b,a+v*b,d,c+v*d
 return a,b,c,d
