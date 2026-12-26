"""Independent literal-word cap and guard audit; no Chart or discovery DP."""
from itertools import product
from collections import deque
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
import json,sys
Q=1<<80
D='123'
def graph(B,L=None):
 L=L or max(map(len,B))-1
 # Build complete legal words of length L directly by suffix checks.
 W=['']
 for k in range(L): W=[w+d for w in W for d in D if not any((w+d).endswith(b)for b in B)]
 ix={w:i for i,w in enumerate(W)}
 E=[[(d,ix[(w+d)[-L:]])for d in D if (w+d)[-L:] in ix and not any((w+d).endswith(b)for b in B)]for w in W]
 live=set(range(len(W)))
 while True:
  t={i for i in live if any(j in live for d,j in E[i])}&{j for i in live for d,j in E[i]if j in live}
  if t==live:break
  live=t
 ids=sorted(live);ren={i:j for j,i in enumerate(ids)}
 W=[W[i]for i in ids];E=[[(int(d),ren[j])for d,j in E[i]if j in live]for i in ids]
 G=[[]for _ in W]
 for i,row in enumerate(E):
  for d,j in row:G[j].append((d,i))
 return W,E,G
def distances(adj,k):
 dist={k:0};par={k:None};q=[k]
 for i in q:
  for d,j in adj[i]:
   if j not in dist:dist[j]=dist[i]+1;par[j]=(i,d);q.append(j)
 return dist,par
def cf_box(word):
 # Build integer continuants directly, independent of discovery interval folds.
 p,a,q,b=0,1,1,0
 for d in map(int,word):p,a,q,b=d*p+a,p,d*q+b,q
 x,y=(F(4*p+a,4*q+b),F(5*p+4*a,5*q+4*b))
 return min(x,y),max(x,y)
def audit_guard(B,R,cap):
 # Enumerate the full centered 2R+1 legal finite windows, not discovery tree.
 # Early stop by shorter cap is intentionally omitted.
 arm=['']
 for _ in range(R):arm=[w+d for w in arm for d in D if not any((w+d).endswith(b)for b in B)]
 v={w:cf_box(w)[1]for w in arm}
 n=0;m=F(0);witness=None
 for l in arm:
  for r in arm:
   w=l[::-1]+'3'+r
   if any(b in w for b in B):continue
   n+=1;x=3+v[l]+v[r]
   assert x<=cap,(l,r,x,cap)
   if x>m:m=x;witness=(l,r)
 return {'legal_full_windows':n,'upper':str(m),'at':witness,'radius':R}
def integer_cap(W,E,G):
 # Exact integer bounds on raw literal de Bruijn states. This graph is
 # independent from the longest-prefix discovery graph, and rounding
 # uses a dyadic grid instead of the discovery decimal grid.
 lo=Q//4;hi=(4*Q+4)//5
 f=[(lo,hi)]*len(W);p=f.copy()
 def advance(v,adj):
  return [(min((Q*Q)//(d*Q+v[j][1])for d,j in row),
           max(-(-(Q*Q)//(d*Q+v[j][0]))for d,j in row))for row in adj]
 for _ in range(70):
  f=advance(f,E);p=advance(p,G)
 best=(0,None,None);count=0
 for i,row in enumerate(E):
  for d,j in row:
   if d!=3:continue
   x=3*Q+p[i][1]+f[j][1];count+=1
   if x>best[0]:best=(x,W[i],W[j])
 return {'upper':str(F(best[0],Q)),'upper_float':float(F(best[0],Q)),'edges3':count,'max_edge':best[1:]}
def membership(B,W,E,w):
 # Find an actual path labelled w; the suffix loop supplies actual bi-infinite realization.
 for i in range(len(W)):
  j=i
  for d in map(int,w):
   z=[k for e,k in E[j]if e==d]
   if not z:break
   j=z[0]
  else:return i,j
def path(par,j):
 out=[]
 while par[j] is not None:
  i,d=par[j];out.append(str(d));j=i
 return ''.join(reversed(out))
def compare(B,C,nameB,nameC):
 # compressed raw proper-prefix independent? Use full literal states for length <=9.
 W,E,G=graph(B);k=W.index('2'*len(W[0]));_,f=distances(E,k);_,r=distances(G,k)
 for w in C:
  p=membership(B,W,E,w)
  if p is None:continue
  i,j=p;v=path(f,i)+w+path(r,j)[::-1]
  L=max(map(len,B+C));repeat=v*((L+len(v)-1)//len(v)+2)
  assert w in repeat and not any(x in repeat for x in B)
  return {'from':nameB,'to':nameC,'included':False,'missing_word':w,'cycle':v}
 return {'from':nameB,'to':nameC,'included':True}
def main():
 old={}
 raw=Path('../repo/research/2026-12-20-width/search/languages.txt').read_text().splitlines()
 for n,line in enumerate(raw):
  if line.startswith(tuple('cp'+str(x)+' 'for x in (10,11,12,13,14,15,18,19,20))):
   b=raw[n-1].split()[3:];old[line.split()[0]]=sorted(set(b)|{w[::-1]for w in b})
 result=[]
 for f in sys.argv[1:]:
  j=json.load(open(f));B=j['bans'];assert sorted(B)==sorted(w[::-1]for w in B)
  W,E,G=graph(B);k=W.index('2'*len(W[0]));dist,_=distances(E,k);back,_=distances(G,k)
  assert len(dist)==len(back)==len(W) and (2,k) in E[k]
  record={'source':f,'literal_states':len(W),'edges':sum(map(len,E)),'max_connector_back':max(back.values()),'max_connector_out':max(dist.values())}
  if 'radius'in j:record['guard']=audit_guard(B,j['radius'],F(j['safe_upper']))
  else:record['guard']=None
  record['greedy_cap']=integer_cap(W,E,G);assert F(record['greedy_cap']['upper'])<F(j['cap'])
  # 4.3 family vs old cp18/19; 4.3075 vs old cp12 and cp15
  Cset=('cp18','cp20')if F(j['cap'])<=F('4.3')else ('cp12','cp15')
  record['comparisons']=[]
  for x in Cset:
   C=old[x];record['comparisons']+=[compare(B,C,f,x),compare(C,B,x,f)]
  result.append(record)
  print(json.dumps(record),flush=True)
if __name__=='__main__':main()
