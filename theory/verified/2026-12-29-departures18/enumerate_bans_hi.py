from itertools import product
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sys
from collections import Counter
J = F(263,1000), F(792,1000)
T = F(4216371,1000000)
for d in [1,2,3]:
    assert J[0]<=1/(d+J[1])<=1/(d+J[0])<=J[1]
def vals(n):
    if not n:return {'':J}
    out={}
    for w,(l,h) in vals(n-1).items():
        for d in '123':
            out[d+w]=(1/(int(d)+h),1/(int(d)+l))
    return out
# All two-sided windows up to radius 6, all shorter possibly asymmetric subwindows.
cache=[vals(i) for i in range(7)]
bans={}
for length in range(1,14):
    for nl in range(7):
        nr=length-nl-1
        if nr<0 or nr>6: continue
        for left,(l0,l1) in cache[nl].items():
            for right,(r0,r1) in cache[nr].items():
                v=3+l0+r0
                if v<=T: continue
                w=left[::-1]+'3'+right
                if any(s in w for s in bans):continue
                bans[w]=v
print(len(bans))
# ensure all exact necessary, reversal closed
assert all(w[::-1] in bans for w in bans)
print(Counter(map(len,bans)))
prefixes=sorted(set(p[:i] for p in bans for i in range(len(p))),key=lambda x:(len(x),x))
ids={p:i for i,p in enumerate(prefixes)}
edges=[]
for p in prefixes:
    row=[]
    for d in '123':
        x=p+d
        if any(x.endswith(w) for w in bans):
            row.append(-1)
        else:
            row.append(ids[max((q for q in prefixes if x.endswith(q)),key=len)])
    edges.append(row)
print('states',len(prefixes))
# Trace of adjacency exactly counts labelled allowed period words (proof in README).
# There is a unique automaton state at every position of any allowed bilateral cycle.
N=int(sys.argv[1]) if len(sys.argv)>1 else 26
tr=[0]*(N+1)
for i in range(len(prefixes)):
    # iterative vectors at origin i
    x=[0]*len(prefixes);x[i]=1
    for n in range(1,N+1):
        y=[0]*len(prefixes)
        for j,a in enumerate(x):
            if not a:continue
            for k in edges[j]:
                if k>=0:y[k]+=a
        x=y
        tr[n]+=x[i]
primitive=[0]*(N+1)
for n in range(1,N+1):
    primitive[n]=(tr[n]-sum(d*primitive[d] for d in range(1,n) if n%d==0))//n
    assert sum(d*primitive[d] for d in range(1,n+1) if n%d==0)==tr[n]
    print(n,tr[n],primitive[n])
obj={'cap':str(T),'bans':{w:str(x) for w,x in sorted(bans.items())},'states':prefixes,'transitions':edges,'closed_words':tr,'primitive_classes':primitive}
Path('enumeration-hi.json').write_text(json.dumps(obj,indent=2)+'\n')
# Canonical C++ header; verified by comparing to the pinned header.
with open('automaton.hpp','w') as f:
    f.write('#include <array>\nconstexpr int STATES='+str(len(prefixes))+', MAXPREFIX='+str(max(map(len,prefixes)))+';\nconstexpr int NEXT[STATES][3]={\n')
    for row in edges: f.write('{'+','.join(map(str,row))+'},\n')
    f.write('};\nconstexpr long long PRIM[] = {'+','.join(map(str,primitive))+'};\n')
