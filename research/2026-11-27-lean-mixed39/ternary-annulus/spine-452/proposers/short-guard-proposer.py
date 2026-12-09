"""Untrusted directional tree proposer, identical bounded-tail structure to
the annulus generator. The checked cap is above sqrt(20), not below it."""
from pathlib import Path
from fractions import Fraction as Q
from functools import cache
from collections import Counter
import re,sys,json
f=Path(sys.argv[1]); out=Path(sys.argv[2])
cap=Q('4.472137')
arms=[]
for A,B in re.findall(r'arms := ⟨\[([^]]*)\], \[([^]]*)\]⟩',f.read_text()):
    def digits(x): return ''.join({'one':'1','two':'2','three':'3'}[w.strip()] for w in x.split(','))
    arms.append((digits(A),digits(B)))
assert len(arms)==126
ps=[]
for a,b in arms:
    x=(a,b)
    if x not in ps:ps.append(x)
print("distinct roots up to reversal",len(ps),flush=True)
@cache
def cf(w):
    l,h=Q(1,4),Q(4,5)
    for d in reversed(w): l,h=1/(int(d)+h),1/(int(d)+l)
    return l,h
def generate(R,a,b,k):
    fixed={-i:d for i,d in enumerate(a,1)}|{0:'3'}|{i:d for i,d in enumerate(b,1)}
    def gen(l,r):
        w=l[::-1]+'3'+r
        if k is None:
            if '313' in w:return '.'
        else:
            i=k-len(l); j=-i
            if any(fixed.get(i+n,c)!=c for n,c in enumerate(w)):return '.'
            if j<0 or j>=len(w):
                if '313' in w:return '.'
            elif '313' in w[:j] or '313' in w[j+1:]:
                return '.'
        x,y=cf(l);u,v=cf(r)
        if 3+y+v<=cap:return '.'
        if len(l)==len(r)==R or 3+x+u>cap:raise ValueError((l,r,k,R,3+x+u,3+y+v))
        left=len(r)==R or len(l)<R and y-x>=v-u
        return ('L' if left else 'R')+''.join(gen(l+c,r) if left else gen(l,r+c) for c in '123')
    return gen('','')
for R in range(8,18):
    table={}
    try:
        t=generate(R,'','',None)
        for a,b in ps:
            sources={}
            for k in range(-R,R+1):
                if k:sources[str(k)]=generate(R,a,b,k)
            table[a+':'+b]=sources
        break
    except ValueError as e:
        print('radius',R,'failed',e.args[0],flush=True)
else: raise SystemExit(1)
print('radius',R,'far',len(t),'near unique',len(set(x for events in table.values() for x in events.values())),'max',max(len(x) for events in table.values() for x in events.values()),flush=True)
out.write_text(json.dumps(dict(radius=R,cap=[cap.numerator,cap.denominator],far=t,near=table,orientation_order=arms)))
