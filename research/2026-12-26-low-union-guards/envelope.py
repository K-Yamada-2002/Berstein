"""Candidate finite-local languages from live multi-language union."""
from grow import build,reduce,trial,Q
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
import json,itertools,sys
raw=Path('../repo/research/2026-12-20-width/search/languages.txt').read_text().splitlines()
old={}
for n,line in enumerate(raw):
 if line.startswith(tuple('cp'+str(x)+' 'for x in (8,9,10,11,12,13,14,15,18,19,20))):
  b=raw[n-1].split()[3:];old[line.split()[0]]=reduce(b+[w[::-1]for w in b])
def load(name):return old.get(name) or tuple(json.load(open(name))['bans'])
def envelope(Bs,L):
 E=[]
 for B in Bs:
  S,R,G=build(B);n=len(E)
  E.extend([[j+n if j>=0 else -1 for j in row]for row in R])
 # Full live graph of union; no mixing arcs.
 st=[('',tuple(range(len(E))))];bans=[];sizes=[]
 for d in range(1,L+1):
  out=[]
  for w,states in st:
   for a in range(3):
    t=tuple(sorted({E[i][a]for i in states if E[i][a]>=0}));v=w+str(a+1)
    if not t:bans.append(v)
    else:out.append((v,t))
  st=out;sizes.append(len(st))
 bb=reduce(bans)
 assert set(bb)=={w[::-1]for w in bb}
 return bb,sizes
def run(names,Ls):
 src=[load(n)for n in names]
 results=[]
 for L in Ls:
  bans,sizes=envelope(src,L)
  b,n,w,h=trial(bans)
  rec={'sources':names,'memory':L,'bans':bans,'states':n,'words10':w,'upper':str(F(b,Q)),'upper_float':b/Q,'hub':h,'source_words':sizes}
  results.append(rec)
  print('+'.join(names),L,len(bans),n,w,b/Q,h,flush=True)
  Path('envelope-'+'+'.join(Path(n).stem for n in names)+'.json').write_text(json.dumps(results,indent=2)+'\n')
if __name__=='__main__':
 for names in [
 ['safe-4.3075-r5.json'],['safe-4.3075-r6.json'],
 ['safe-4.3075-r4.json','cp12'],['safe-4.3075-r5.json','cp12'],
 ['safe-4.3075-r5.json','cp15'],['safe-4.3-r4.json','cp20'],
 ['safe-4.3-r5.json','cp20'],['safe-4.305-r5.json','cp15'],
 ]:run(names,range(6,10))
