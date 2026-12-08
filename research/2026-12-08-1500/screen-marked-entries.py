"""Explore shorter and locally altered marked arms at fixed guard hypotheses."""
from fractions import Fraction as F
from pathlib import Path
import itertools,sys,runpy,json
D=runpy.run_path(str(Path(__file__).resolve().with_name('marked-exact-envelope.py')))
G,C=D['graph'],D['endpoints']
p=Path(sys.argv[1]); b=json.loads(p.read_text());B=b['bans'];lo=F(b['threshold']);hi=F('4.37347684')
L,R=b['root']
def window(w):
 v,u=F(1,4),F(4,5)
 for c in reversed(w):v,u=1/(int(c)+u),1/(int(c)+v)
 return v,u
def edits(w):
 return {w[:i]+c+w[i+1:] for i in range(len(w))for c in '123' if w[i]!=c}
roots={(L[:i],R[:j]) for i in range(2,len(L)+1)for j in range(2,len(R)+1)}
roots.update((y,R)for y in edits(L));roots.update((L,y)for y in edits(R))
roots.update((L+z,R)for z in '123');roots.update((L,R+z)for z in '123')
rows=[]
for l,r in sorted(roots,key=lambda q:(sum(map(len,q)),q)):
 if any(x in w for x,w in itertools.product(B,(l,r))):continue
 a,c=window(l);d,e=window(r)
 if 3+a+d>lo or 3+c+e<hi:continue
 y=C(G(B,l,r),48)
 low,high=map(F,(y['lower'],y['upper']))
 rows.append(dict(root=[l,r],exact_bound_enclosure=[str(low),str(high)],upper=float(high),lower=float(low),
   beats=high<=lo,strict_failure_of_this_uniform_G_bound=low>lo))
print(json.dumps(dict(bans=B,threshold=str(lo),shape_bracket_candidates=len(rows),options=rows),indent=2))
