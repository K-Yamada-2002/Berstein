"""Identify every tie in the K=2 graph and its nine-local SFT envelope.
All edges either have an exact finite-CF upper bound strictly below
the B periodic witness, or their infinite extremal words are exactly
that witness up to reversal. This certifies equality, not just proximity.
"""
from fractions import Fraction as F
from math import lcm,isqrt
import json,sys,os
from pathlib import Path
from switch_graph import build,alphabet,Language,cf_outer
from finite_type import suffix_graph
from sft_envelope import reverse
from language import cf_matrix
def periodic(G,state):
 S=frozenset([state]);seen={};digits=[];par=0
 while (S,par) not in seen:
  seen[S,par]=len(digits)
  choices={d for v in S for d in G[v]}
  a=min(choices)if par==0 else max(choices)
  digits.append(a);S=frozenset(u for v in S for u in G[v].get(a,()));par^=1
 k=seen[S,par];assert k<len(digits)
 return tuple(digits[:k]),tuple(digits[k:])
def prefix(p,n):
 s,c=p
 return (s+c*((max(0,n-len(s))+len(c)-1)//len(c)))[:n]
def equal(p,q):
 n=max(len(p[0]),len(q[0]))+lcm(len(p[1]),len(q[1]))
 return prefix(p,n)==prefix(q,n)
def digits(s):return tuple(map(int,s))
B1=(digits('121133'),digits('1323'));B2=(digits('112313'),digits('2313'))
def outer(p,n=100):return cf_outer(prefix(p,n))
def squarefree(n):
 s=1;k=2
 while k*k<=n:
  if n%(k*k)==0:n//=k*k;s*=k
  else:k+=1
 return s,n
def expression(periodic):
 stem,cycle=periodic;p,u,q,v=cf_matrix(cycle)
 # v*x^2 +(q-u)x-p=0
 fac,rad=squarefree((q-u)**2+4*v*p)
 x=F(u-q,2*v);y=F(fac,2*v)
 p,u,q,v=cf_matrix(stem)
 # (p+u*(x+y√rad))/(q+v*(x+y√rad))
 a,b,c,d=F(p)+u*x,u*y,F(q)+v*x,v*y
 den=c*c-rad*d*d
 return (a*c-rad*b*d)/den,(b*c-a*d)/den,rad
def check(G,R,label):
 f={v:periodic(G,v)for v in G};b={v:periodic(R,v)for v in G}
 Ff={v:outer(w)for v,w in f.items()};Bb={v:outer(w)for v,w in b.items()}
 wlo=3+outer(B1)[0]+outer(B2)[0];whi=3+outer(B1)[1]+outer(B2)[1]
 strict=tie=0;witness=[]
 for v,g in G.items():
  for d,S in g.items():
   for u in S:
    upper=d+Bb[v][1]+Ff[u][1]
    if upper<wlo:strict+=1
    else:
     # At a tie verify exact eventual-periodic CF labels, not decimals.
     l,r=b[v],f[u]
     assert d==3 and ((equal(l,B1)and equal(r,B2))or(equal(l,B2)and equal(r,B1))),(label,v,d,u,l,r)
     tie+=1;witness.append((str(v),d,str(u),l,r))
 assert tie>0
 ea,eb=expression(B1),expression(B2)
 assert ea[2]==eb[2]==10 and 3+ea[0]+eb[0]==F(38327,7982) and ea[1]+eb[1]==F(-1241,7982)
 print(json.dumps(dict(label=label,states=len(G),strict_edges=strict,tied_edges=tie,max_expression=['38327','-1241','10','7982'],ties=witness,cap_lower=str(wlo),cap_upper=str(whi))),flush=True)
def main():
 G,R=build(2);check(G,R,'switch K=2')
 rec=json.loads(Path(__file__).with_name('safe-envelope-9-sym.json').read_text())
 H=suffix_graph(Language(alphabet,map(digits,rec['bans'])));check(H,reverse(H),'9-local symmetric SFT')
if __name__=='__main__':main()
