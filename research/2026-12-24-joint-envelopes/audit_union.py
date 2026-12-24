"""Independent audit of minimal joint SFT envelopes. Literal finite words,
bi-extendability pruning, raw integer DP, exact periodic tie and high witness.
No discovery automaton or minimal-absent-word routines are imported."""
from pathlib import Path
from itertools import product
from fractions import Fraction as F
from math import isqrt
import json,sys
N=int(sys.argv[1]);A=json.loads(Path(sys.argv[2]).read_text())['bans'];B=(json.loads(Path(sys.argv[3]).read_text())['bans'] if sys.argv[3].endswith('.json') else Path(sys.argv[3]).read_text().split());C=json.loads(Path(sys.argv[4]).read_text())['bans'];ABC='123';Q=10**24;cap=F('4.268763')
assert max(map(len,C))==N
assert all(set(x)=={w[::-1]for w in x}for x in(A,B,C))

def words(n):return map(''.join,product(ABC,repeat=n))
def raw_words(bans,n):
 E={w for w in words(n)if not any(d in w for d in bans)}
 while True:
  V={w[:-1]for w in E}&{w[1:]for w in E}
  E1={w for w in E if w[:-1]in V and w[1:]in V}
  if E1==E:return E
  E=E1
WA=raw_words(A,N);WB=raw_words(B,N);WC=raw_words(C,N);assert WC==WA|WB
assert WA-WB and WB-WA

def graph(W):
 V=sorted({w[:-1]for w in W});assert set(V)=={w[1:]for w in W};idx={w:i for i,w in enumerate(V)};G=[[]for _ in V];R=[[]for _ in V]
 for w in sorted(W):i,j=idx[w[:-1]],idx[w[1:]];d=int(w[-1]);G[i].append((d,j));R[j].append((d,i))
 assert all(G)and all(R);return G,R,V

def tail(G,n=64):
 x=[(0,Q,0,Q)]*len(G)
 for _ in range(n):
  y=[]
  for es in G:
   v=[(Q*Q//(d*Q+x[j][3]),-(-Q*Q//(d*Q+x[j][2])),Q*Q//(d*Q+x[j][1]),-(-Q*Q//(d*Q+x[j][0])))for d,j in es]
   y.append((min(z[0]for z in v),min(z[1]for z in v),max(z[2]for z in v),max(z[3]for z in v)))
  x=y
 return x

def extremal(G,i):
 S=frozenset([i]);seen={};word=[];par=0
 while (S,par)not in seen:
  seen[S,par]=len(word);d=min(d for v in S for d,j in G[v])if par==0 else max(d for v in S for d,j in G[v]);word.append(d);S=frozenset(j for v in S for e,j in G[v]if e==d);par^=1
 k=seen[S,par];return word[:k],word[k:]

def mat(w):
 a,b,c,d=1,0,0,1
 for n in w:a,b,c,d=b,a+n*b,d,c+n*d
 return a,b,c,d

def exact(s,p):
 a,b,c,d=mat(p);disc=(a-d)**2+4*b*c;u=isqrt(disc//10);assert 10*u*u==disc and c>0
 x,y=F(a-d,2*c),F(u,2*c);a,b,c,d=mat(s);X,Y=a*x+b,a*y;U,V=c*x+d,c*y;den=U*U-10*V*V;assert den
 return (X*U-10*Y*V)/den,(Y*U-X*V)/den

def outer(p,depth=100):
 s,c=p;w=(s+c*depth)[:depth];a,b,c,d=mat(w);return tuple(sorted((F(b,d),F(a+b,c+d))))

def inspect(W):
 G,R,V=graph(W);l=tail(R);r=tail(G);edge_count=0;ties=[];lo=(80*Q-isqrt(10*Q*Q)-1)//18;u=0;strict=0
 for i,es in enumerate(G):
  for a,j in es:
   if a!=3:continue
   edge_count+=1;h=3*Q+l[i][3]+r[j][3];u=max(u,h)
   if h<lo:strict+=1;continue
   L,Rt=extremal(R,i),extremal(G,j);x,y=exact(*L);z,t=exact(*Rt);assert (3+x+z,y+t)==(F(40,9),F(-1,18)),(i,j,L,Rt)
   ties.append(dict(left=[''.join(map(str,x))for x in L],right=[''.join(map(str,x))for x in Rt],coeff=['40/9','-1/18']))
 assert ties and F(u,Q)<cap
 return dict(states=len(G),edges=sum(map(len,G)),central3_edges=edge_count,strict=strict,ties=ties,upper=str(F(u,Q)))

# The minimal memory N is certified by a concrete higher-than-cap
# periodic witness in the joint (N-1)-word envelope. Every shorter SFT
# containing both must permit this word. Derive its finite set of factors
# directly, and verify them in the union's actual (N-1)-words.
Wshort={v for w in WC for v in(w[:-1],w[1:])};G,R,V=graph(Wshort);l=tail(R);r=tail(G)
high,i,j=max((3*Q+l[i][2]+r[j][2],i,j)for i,E in enumerate(G)for d,j in E if d==3);assert F(high,Q)>cap
L,Rt=extremal(R,i),extremal(G,j);s,p=L;u,q=Rt;w=(s+p*(N+1))[::-1]+[3]+u+q*(N+1);ws=''.join(map(str,w));assert all(ws[k:k+N-1]in Wshort for k in range(len(ws)-N+2))
a=3+outer(L)[0]+outer(Rt)[0];assert a>cap
print(json.dumps(dict(N=N,bans=C,actual_counts=[len(WA),len(WB),len(WC)],strict_new_vs_Y6=min(WB-WA),strict_new_vs_F4_background=min(WA-WB),exact_cap=['40/9','-1/18','sqrt(10)'],sharp=inspect(WC),minimal_memory=N,shorter_counterexample=dict(left=[''.join(map(str,x))for x in L],right=[''.join(map(str,x))for x in Rt],lower=str(a),all_factors_in_union=True)),indent=2))
