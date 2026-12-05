"""Bind the only two unresolved finite-window leaves to their sharp extrema."""
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
import json,sys
T=json.loads(Path(sys.argv[1]).read_text())
floor=Q(T['threshold'])
B2=Q(14,739)**2*53295
assert floor==Q('4.3734768351665')
assert floor*floor<B2<Q('4.373476835166522')**2<Q('4.373476835167')**2
assert Q('4.373476835166522')-floor<Q(1,10**13)
assert T['radius']==20 and T['root']==['11133','12132']
assert {r['position']for r in T['near']}==set(range(-20,21))-{0}
assert all(r['passed'] and Q(r.get('max_accepted',0))<=floor for r in T['near'])
assert T['bulk']['unresolved_count']==2 and not T['bulk']['passed']
W=T['bans'];assert {w[::-1]for w in W}==set(W)
def legal(w):return not any(p in w for p in W)
A=sorted({w[:j]for w in W for j in range(len(w)) if legal(w[:j])},key=lambda w:-len(w))
def context(w):return next(z for z in A if w.endswith(z))
edges={s:{k:context(s+k)for k in '123'if legal(s+k)}for s in A}
# Every legal suffix has an infinite completion. The greedily best
# next digit is therefore best even against a merely finite legal prefix.
assert all(edges.values())
for s in A:assert all(k in edges for k in edges[s].values())
def max_tail(w):
    # The already known local central 3 contributes only to the initial
    # suffix state; the right and left profiles have the same bans.
    assert legal('3'+w)
    s=context('3'+w); seen={}
    while (s,len(w)%2) not in seen:
        seen[s,len(w)%2]=len(w)
        d=(min if len(w)%2==0 else max)(edges[s])
        s=edges[s][d];w+=d
    j=seen[s,len(w)%2]
    return w[:j],w[j:]
def matrix(w):
    a,b,c,d=1,0,0,1
    for k in reversed(w):a,b,c,d=c,d,a+int(k)*c,b+int(k)*d
    return a,b,c,d
def exact(a,b):
    A,B,C,D=matrix(b)
    det=(D-A)**2+4*C*B
    assert C>0 and det%53295==0
    u=isqrt(det//53295)
    assert u*u*53295==det
    x,y=Q(A-D,2*C),Q(u,2*C)
    A,B,C,D=matrix(a)
    p,q,r,s=A*x+B,A*y,C*x+D,C*y
    den=r*r-53295*s*s
    return (p*r-53295*q*s)/den,(q*r-p*s)/den
records=[]
for a,b,*_ in T['bulk']['unresolved']:
    assert len(a)==len(b)==20 and legal(a[::-1]+'3'+b)
    E=[max_tail(z)for z in [a,b]]
    for p,c in E:
        assert all(z not in p+c*(8+len(p))for z in ['33','23121'])
    x,y=map(lambda z:exact(*z),E)
    f,g=3+x[0]+y[0],x[1]+y[1]
    assert f==0 and g==Q(14,739)
    records.append(dict(forced=[a,b],greedy=E,ratio=str(g),radicand=53295,absent_in_each=['33','23121']))
# One legal right half approaches the bulk extremal phase infinitely often.
P='312121213111'; assert legal(P*3)
assert legal(T['root'][0]+'2'*16)
assert legal(T['root'][1]+'2'*16+P*3)
realizing=[]
for j,d in enumerate(P):
    if d!='3':continue
    left=''.join(P[(j-i)%len(P)]for i in range(1,len(P)+1))
    right=''.join(P[(j+i)%len(P)]for i in range(1,len(P)+1))
    a,b=exact('',left),exact('',right)
    if 3+a[0]+b[0]==0 and a[1]+b[1]==Q(14,739):realizing.append(j)
assert realizing
print(json.dumps(dict(periodic_graft=P,realizing_periodic_phases=realizing,finite_cut=str(floor),max_near=20,all_near_pass=True,bulk_cases=T['bulk']['cases'],
  live_suffixes=len(A),exceptional_leaves=records,
  conclusion='all unmarked local values < sharp algebraic bulk cap; supremum by distant periodic grafts'),indent=2))
