"""Exact outer endpoint arithmetic for guarded root bands. Each listed
band is conditional on actual closure of the input candidate table.
"""
from fractions import Fraction as F
from pathlib import Path
import json,sys
p=Path(sys.argv[1]);rows=Path(sys.argv[2]);root=757117;lines=(p/'chart').read_text().splitlines();N,W,D,T,Q=map(int,lines[0].split());assert (N,W,D)==(56,419,208);st=[list(map(int,l.split()))for l in lines[1:N+1]];A=[16,7];words=['1211122','1122121']
def cf(w,t):
 for d in reversed(w):t=1/(int(d)+t)
 return t
def box(i,w):
 x=st[i][5:];l=sorted(cf(w,F(z,Q))for z in x[:2]);h=sorted(cf(w,F(z,Q))for z in x[2:]);return (h,l)if len(w)%2 else(l,h)
B=[box(i,w)for i,w in zip(A,words)];guard=F('4032972876912661212132620192206267220895892767688915875107467243397/935356880230286781491948104206719791153315464337715112809093660672');oldlo=F('4.31180159050316831821970');oldhi=F('4.52')
def endpoints(a,b):
 l,h=F(D-b,D),F(D-a,D);lo=3+sum((1-l)*x[0][1]+l*x[1][1]for x in B);hi=3+sum((1-h)*x[0][0]+h*x[1][0]for x in B);assert lo<hi;return lo,hi
# Both literal q and ratio bin independently checked in separate root audit.
with rows.open()as ff:
 for k,l in enumerate(ff):
  if k==root:break
v=list(map(int,l.split()));out=[]
for a,b in zip(v[::2],v[1::2]):
 lo,hi=endpoints(a,b);out.append({'normalized':[a,b],'physical':[str(lo),str(hi)],'decimal':[float(lo),float(hi)],'guarded':lo>guard,'overlaps_old_certified_interval':max(lo,oldlo)<=min(hi,oldhi)})
print(json.dumps({'row':root,'table':rows.name,'bands':out,'guard':str(guard),'scope':'conditional on table closure only'},indent=2))
