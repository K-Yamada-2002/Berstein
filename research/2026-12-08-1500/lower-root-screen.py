from fractions import Fraction as F
from pathlib import Path
import itertools,json,sys,runpy
D=runpy.run_path(str(Path(__file__).with_name('marked-exact-envelope.py')))
T=F(sys.argv[2]);floor=T-F(1,200000);ceil=T+F(1,200000)
x=next(z for z in map(json.loads,Path(sys.argv[1]).read_text().splitlines()) if F(z['target'])==T)
J=F(1,4),F(4,5)
def rough(w):
 a,b=J
 for c in reversed(w):a,b=1/(int(c)+b),1/(int(c)+a)
 return a,b
def legal(w,B):return not any(v in w for v in B)
rows=[]
for k,b in enumerate(x['ranked']):
 B=b['bans'];S=set()
 for l,r,_,_ in b['root_hulls']:
  for d,e in itertools.product(['','1','2','3'],repeat=2):
   a,c=l+d,r+e
   if not legal(a,B) or not legal(c,B):continue
   al,ah=rough(a);bl,bh=rough(c)
   if 3+al+bl<=floor and 3+ah+bh>=ceil:S.add((a,c))
 for l,r in sorted(S,key=lambda z:(len(z[0])+len(z[1]),z)):
  C=D['endpoints'](D['graph'](B,l,r),45)
  if F(C['upper'])<=floor:
   rows.append(dict(rank=k,bans=B,root=[l,r],threshold=str(floor),upper=str(ceil),exact_cap_bracket=[C['lower'],C['upper']],states=C['states']))
   break
print(json.dumps(dict(target=str(T),cases=len(x['ranked']),guards=rows),indent=2))
