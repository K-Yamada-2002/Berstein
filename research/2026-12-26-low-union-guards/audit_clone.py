from pathlib import Path
from fractions import Fraction as F
import json,sys,collections
def read(p):
 ls=Path(p).read_text().splitlines();N,W,D,T,Q=map(int,ls[0].split());s=[list(map(int,x.split()))for x in ls[1:N+1]]
 c=list(map(int,ls[N+1].split()));g=[list(map(int,x.split()))for x in ls[N+2:]]
 return N,W,D,T,Q,s,c,g
for name in sys.argv[1:]:
 p=Path(name);proj=json.load(open(p/'projection.json'))['map'];N,W,D,T,Q,S,c,g=read(p/'chart');n,w,d,t,q,U,k,h=read('cap430/chart')
 assert (W,D,T,Q)==(w,d,t,q) and c==k and len(proj)==N
 if name.endswith('12only'):h=h[1:] # same 12 menu
 assert len(g)==len(h)
 groups=collections.defaultdict(list);edges=menus=0
 for i,s in enumerate(S):
  j=proj[i];u=U[j];groups[j].append(i);assert s[5:]==u[5:] and u[3]<=s[3]<s[4]<=u[4]
  for a,(x,y) in enumerate(zip(s[:3],u[:3]),1):
   if x<0:assert y<0;continue
   assert proj[x]==y
   lo,hi=F(S[x][3],Q),F(S[x][4],Q)
   assert lo<=1/(a+F(s[4],Q))<=1/(a+F(s[3],Q))<=hi
   edges+=1
  for row,old in zip(g,h):
   x,y=row[i],old[j]
   if x<0:assert y<0;continue
   assert proj[x]==y and S[x][3]<=s[3]<s[4]<=S[x][4]
   menus+=1
 # Full mapping of deleted old rows to all new clone rows that preserve geometry.
 triples=[];seen=set()
 for ln in Path('cap430/raw.rows.deletions').read_text().splitlines():
  r,a=map(int,ln.split());g0,k0=divmod(r,W);i,j=divmod(g0//2,n);sign=g0%2
  for x in groups[i]:
   for y in groups[j]:
    v=(2*(x*N+y)+sign)*W+k0
    if (v,a)not in seen:seen.add((v,a));triples.append((r,v,a))
 (p/'projected-deletions.txt').write_text(''.join(f'{v} {a}\n'for r,v,a in triples))
 (p/'projection-atoms.json').write_text(json.dumps(triples)+'\n')
 print(json.dumps({'name':name,'N':N,'digit_edges':edges,'zero_menu_edges':menus,'projected_deletions':len(triples),'expanded_states':{i:len(x)for i,x in groups.items()if len(x)>1}}))
