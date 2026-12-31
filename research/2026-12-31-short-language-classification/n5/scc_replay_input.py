'''Read the clause certificate; don't trust its counts/maxima. Exact backwards
CF lower arithmetic and literal word masks, then stream to independent C++.
'''
import json,sys
from fractions import Fraction as F
x=json.load(open(sys.argv[1]));n=x.get('n',x.get('L'));D={w:k for k,w in enumerate(x['orbits'])};cap=F(x['cap']);assert len(D)<128 and x['processed']==len(x['constraints'])
def low(w):
 a,b=F(0),F(1)
 for d in map(int,reversed(w)):a,b=1/(d+b),1/(d+a)
 return a
clauses=list(x['constraints'])
if len(sys.argv)>2:
 y=json.load(open(sys.argv[2]));assert y['complete'];clauses.extend(c for step in y['steps']for c in step['clauses'])
print(n,len(D),len(clauses))
for q in x['orbits']:print(q)
for m,w in clauses:
 R=len(w)//2;assert w[R]=='3';assert 3+low(w[:R][::-1])+low(w[R+1:])>cap
 A={w[i:i+n]for i in range(len(w)-n+1)};m0=sum(1<<D[q]for q in {min(v,v[::-1])for v in A}if '3'in q);assert m==m0
 print(m)
