from pathlib import Path
from fractions import Fraction as F
from math import floor,ceil
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'research/2026-12-01-rational-state'))
from rational_cf_product import main
name=sys.argv[1]
if name=='W13':
 guards='1313,21312,311131213,312131113,3131,131212131,2121311131212';root='111321/121331'
 lo,hi=F('4.373637185009'),F('4.37367');targets=[]
 for q in range(2,30000):
  for p in range(ceil(q*lo),floor(q*hi)+1):
   a=F(p,q)
   if a.denominator==q:targets.append(a)
   if len(targets)>=18:break
  if len(targets)>=18:break
else:
 guards='131,31323,32313';root='11/11'; targets=[F(21*q+e,5*q)for q in [141,197,241,367,499,997,3997,20003] for e in [-1,1]]
for t in targets:
 r=main(str(t),guards,root,45000)
 print(json.dumps(r),flush=True)
