"""Independent literal audit for the 26-ban envelope and exclusion witnesses.
A finite legal word containing a height >4.3118, embedded in a graph loop,
is a lower witness to a language maximum, not a spectrum gap."""
from pathlib import Path
import sys,json
from fractions import Fraction as F
src=Path(sys.argv[1]).resolve();sys.path.insert(0,str(src/'2026-12-26-low-union-guards'))
from audit_literal import graph,distances,integer_cap,compare,cf_box,path
here=Path(__file__).parent
R=json.load(open(src/'2026-12-26-hazel-union-r11/union.json'));C=json.load(open(here/'union26.json'))['bans'];B=json.load(open(here/'L10.json'))['bans']
assert set(B)<set(C)<set(R['bans'])
def cap(b):
 W,E,G=graph(b);hub=W.index('2'*len(W[0]));a,_=distances(E,hub);c,_=distances(G,hub);assert len(a)==len(c)==len(W)
 return dict(states=len(W),edges=sum(map(len,E)),cap=integer_cap(W,E,G))
res=cap(C);assert F(res['cap']['upper'])<F('4.311667731')
inc=[compare(R['bans'],C,'r11','26'),compare(C,R['bans'],'26','r11')]
assert inc[0]['included'] and not inc[1]['included']
# Exact DP for a *finite* maximizing tail with fixed last value 1/2,
# then bound the resulting legal branch with its arbitrary continuation J.
def witness(b,radius=24):
 W,E,G=graph(b);hub=W.index('2'*len(W[0]))
 # Use integer grid merely to select actual paths, never for proof of lower height.
 Q=1<<70
 def select(adj):
  lo=hi=[Q//2]*len(W); mins=[];maxs=[]
  for _ in range(radius):
   newlo=[];newhi=[];al=[];ah=[]
   for row in adj:
    c=[(Q*Q//(d*Q+hi[j]),d,j)for d,j in row];e=[(Q*Q//(d*Q+lo[j]),d,j)for d,j in row]
    l=min(c);h=max(e);newlo.append(l[0]);newhi.append(h[0]);al.append(l[1:]);ah.append(h[1:])
   mins.append(al);maxs.append(ah);lo,hi=newlo,newhi
  def trace(i,wantmax=True):
   s=''
   for k in reversed(range(radius)):
    d,i=(maxs if wantmax else mins)[k][i];s+=str(d);wantmax=not wantmax
   return s,i
  return hi,trace
 l,back=select(G);r,fore=select(E)
 _,i,j=max((3*Q+l[i]+r[j],i,j)for i,row in enumerate(E)for d,j in row if d==3)
 a,x=back(i);c,y=fore(j)
 lb=3+cf_box(a)[0]+cf_box(c)[0];assert lb>F('4.3118'),(b,lb)
 _,p=distances(E,hub);_,q=distances(G,hub)
 w=path(p,x)+a[::-1]+'3'+c+path(q,y)[::-1]
 pos=len(path(p,x))+radius
 assert w[pos]=='3';loop=(w*((max(map(len,b))+len(w)-1)//len(w)+3))
 assert all(t not in loop for t in b)
 # Assert exact branch follows literal graph and ends at hub.
 k=hub
 for d in w:k=next(j for e,j in E[k]if e==int(d))
 assert k==hub
 return dict(period=w,center=pos,left=a,right=c,lower=str(lb),lower_float=float(lb))
wit=witness(B);extra=sorted(set(R['bans'])-set(B));grp=[tuple(sorted({w,w[::-1]}))for w in extra if w<=w[::-1]]
selected=tuple(sorted(set(C)-set(B)));assert selected in grp
record=[]
for g in grp:
 if g==selected:continue
 # Re-use the same exact period wherever it avoids the alternative group.
 w=wit['period'];repeat=w*((max(map(len,g))+len(w)-1)//len(w)+3)
 v=wit if all(x not in repeat for x in g)else witness(sorted(set(B)|set(g)))
 record.append(dict(group=g,witness=v))
print(json.dumps(dict(final=res,inclusions=inc,base=wit,selected=selected,rejected=record),indent=2))
