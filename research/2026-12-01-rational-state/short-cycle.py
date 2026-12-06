"""Optional exact discovery: small lassos in a complete reachable rational graph."""
import json,sys
from collections import deque
from functools import cache
from fractions import Fraction as Q
from itertools import product
from math import gcd
from time import monotonic
from rational_cf_product import act, CORNERS, split
from audit_rational_lasso import witness
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
H,B,R,*arg=sys.argv[1:];u,v=(lambda r:(r.numerator,r.denominator))(Q(H)-3)
B=B.split(',');L,R=R.split('/');cap=int(arg[0])if arg else 230000
J=max(map(len,B))-1
@cache
def possible(z):
    if max(map(abs,z))>9*v:return False
    a,b,c,d=z
    vals=[a*x*y+b*x*h+c*p*y+d*p*h for (x,p),(y,h) in CORNERS]
    return min(vals)<=0<=max(vals)
@cache
def opts(s):return [(int(d),(s+d)[-J:])for d in '123' if not any(w in s+d for w in B)]
def nxt(s):
    a,b,c=s
    for j,w in enumerate((b,c)):
        for d,k in opts(w):
            z=act(a,j,d)
            if possible(z):yield ((z,k,c) if not j else (z,b,k)),(j,d)
A=(0,v,v,-u)
for i,s in enumerate((L,R)):
    for d in s:A=act(A,i,int(d))
S=(A,L[-J:],R[-J:]);i=0;used={S:0};nodes=[S];prev=[None];dist=[0];adj=[]
t=monotonic()
while i<len(nodes):
    a=[]
    for z,e in nxt(nodes[i]):
        j=used.get(z)
        if j is None:
            if len(nodes)>=cap:
                print(json.dumps(dict(result='capped-no-conclusion',states=len(nodes))));sys.exit(0)
            j=len(nodes);used[z]=j;nodes.append(z);prev.append((i,e));dist.append(dist[i]+1)
        a.append((j,e))
    adj.append(a);i+=1
xs=[];ys=[];back=[[]for _ in nodes]
for i,tops in enumerate(adj):
    for j,e in tops:xs.append(i);ys.append(j);back[j].append((i,e))
from numpy import ones
G=csr_matrix((ones(len(xs),dtype='i1'),(xs,ys)),shape=(len(nodes),len(nodes)))
count,group=connected_components(G,directed=True,connection='strong')
from collections import Counter
size=Counter(int(q)for q in group)
# Try shortest directed returns on the first 96 cyclic states by access depth.
cand=[s for s,x in enumerate(group) if size[x]>1 or any(s==j for j,e in adj[s])][:96]
best=None;out=None
for a in cand:
    gp=group[a];sz=size[gp];seen={a:None};queue=deque([a]);target=-1;exit_edge=None
    while queue:
        s=queue.popleft()
        for j,e in adj[s]:
            if j==a:
                target=s;exit_edge=e;queue.clear();break
            if group[j]!=gp or j in seen:continue
            seen[j]=(s,e);queue.append(j)
        if target!=-1:break
    assert exit_edge
    cycle=[exit_edge]
    s=target
    while s!=a:
        s,e=seen[s];cycle.append(e)
    cycle.reverse()
    path=[];s=a
    while s:
        s,e=prev[s];path.append(e)
    path.reverse()
    x,y=split(path);p,q=split(cycle)
    if not p or not q:raise AssertionError("one-sided cycle")
    score=(len(cycle)+len(path),len(cycle),len(path))
    if best is not None and score>=best:continue
    best=score
    out=dict(status='exact-positive',height=H,language=B,prefixes=(L+x,R+y),periods=(p,q),
      reachable=len(nodes),sccs=count,cycle_scc=sz,sampled_cyclic_starts=len(cand),prefix_count=len(path),cycle_count=len(cycle))
if out:
    witness(out)
    out['seconds']=monotonic()-t
    print(json.dumps(out))
else: print(json.dumps(dict(status='excluded-relative-to-root',height=H,states=len(nodes),seconds=monotonic()-t)))
