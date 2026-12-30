from collections import defaultdict, deque
from fractions import Fraction as F
from math import isqrt
from decimal import Decimal,localcontext
from pathlib import Path
import json
INPUT=json.load(open(Path(__file__).with_name('literal-input.json')))
BASE=tuple(INPUT['bans'])
EXTRA=tuple(INPUT['extra'])
B=F(87886987,19977326),-F(1,547324),-F(1,146)
P=10**100
def sqrt_bounds(k):
    q=isqrt(k*P*P)
    return F(q,P),F(q+1,P)
a,b,c=B
l10,h10=sqrt_bounds(10);l165,h165=sqrt_bounds(165)
BL=a+b*h10+c*h165;BH=a+b*l10+c*l165
assert BL<BH<F('4.311350055452570359')
def machine(bans,stems=('111111','1231')):
    # Prefix automaton using longest proper suffix, generated independently.
    pre=sorted({v[:j] for v in bans for j in range(len(v))},key=lambda x:(-len(x),x))
    def step(s,d):
        t=s+str(d)
        if any(t.endswith(v)for v in bans):return None
        return next(u for u in pre if t.endswith(u))
    def read(w):
        s=''
        for d in w:s=step(s,d);assert s is not None
        return s
    roots=[read(w)for w in stems]
    nodes=list(dict.fromkeys(roots));E=[]
    for s in nodes:
        for d in (1,2,3):
            t=step(s,d)
            if t is None:continue
            E.append((s,d,t))
            if t not in nodes:nodes.append(t)
    return roots,nodes,E
roots,nodes,E=machine(BASE+EXTRA)
print("literal",len(nodes),len(E),file=__import__("sys").stderr)
# Reverse the legal rooted graph, inserting only the two exact central crossings.
G=defaultdict(list)
for i,d,j in E:G['f',i].append((d,('f',j)));G['r',j].append((d,('r',i)))
stems=('111111','1231')
for n,w in enumerate(stems):
    i=('r',roots[n]);cross=w[::-1]+'3'+stems[1-n]
    for p,d in enumerate(cross):
        j=('f',roots[1-n])if p+1==len(cross)else('cross',n,p)
        G[i].append((int(d),j));i=j
live=set(G)
while True:
    S={i for i in live if any(j in live for d,j in G[i])}
    if S==live:break
    live=S
def greedy(i,maximize=True):
    S=frozenset((i,));w='';seen={}
    while (S,len(w)%2)not in seen:
        seen[S,len(w)%2]=len(w)
        choices=[(d,j)for i in S for d,j in G[i]if j in live]
        d=(min if (len(w)%2==0)==maximize else max)(d for d,j in choices)
        S=frozenset(j for e,j in choices if e==d);w+=str(d)
    n=seen[S,len(w)%2];return w[:n],w[n:]
def enclose(path,n=200):
    w,p=path;v=(w+p*(1+n//len(p)))[:n]
    l,h=F(0),F(1)
    for d in reversed(list(map(int,v))):l,h=1/(d+h),1/(d+l)
    return l,h
def mat(w):
    # Matrix products applied from right to left, independent implementation.
    a,b,c,d=1,0,0,1
    for k in reversed(list(map(int,w))):a,b,c,d=c,d,a+k*c,b+k*d
    assert abs(a*d-b*c)==1
    return a,b,c,d
def exact(path):
    w,p=path;a,b,c,d=mat(p);disc=(d-a)**2+4*b*c
    k=max(i for i in range(1,isqrt(disc)+1)if disc%(i*i)==0);h=disc//(k*k)
    x,y=F(a-d,2*c),F(k,2*c)
    a,b,c,d=mat(w);u,v=a*x+b,a*y;z,t=c*x+d,c*y
    den=z*z-h*t*t
    return (u*z-h*v*t)/den,(v*z-u*t)/den,h
rows=[]
for i,d,j in E:
    if d!=3 or ('r',i)not in live or ('f',j)not in live:continue
    L,R=greedy(('r',i)),greedy(('f',j))
    lo,hi=enclose(L);a,b=enclose(R)
    rows.append((3+lo+a,3+hi+b,i,j,L,R))
ties=[];smaller=[]
for lo,hi,i,j,L,R in rows:
    if hi<BL:smaller.append(hi);continue
    x,y=exact(L),exact(R)
    s={10:F(0),165:F(0)}
    for p,q,h in (x,y):s[h]+=q
    assert (3+x[0]+y[0],s[10],s[165])==B,(i,j,L,R,x,y)
    ties.append(dict(edge=[i,j],left=L,right=R,terms=[[str(x[0]),str(x[1]),x[2]],[str(y[0]),str(y[1]),y[2]]]))
assert ties
# The sole noncentral 3 in the fixed right stem; both prefixes odd, hence
# minimizing continuation maximizes the corresponding fractional-linear image.
def extend(w,path):return w+path[0],path[1]
u=enclose(extend('213111111',greedy(('f',roots[0]),False)))[1]
v=enclose(extend('1',greedy(('f',roots[1]),False)))[1]
fixed=3+u+v
assert fixed<BL
# Actual all-2 padding on literal machine, independently find hub via enough 2s.
out=defaultdict(list);rev=defaultdict(list)
for i,d,j in E:out[i].append((d,j));rev[j].append((d,i))
hub=next((i for i in nodes if (2,i) in out[i]),None);assert hub is not None
pad={hub:''};todo=deque([hub])
while todo:
    j=todo.popleft()
    for d,i in rev[j]:
        if i not in pad:pad[i]=str(d)+pad[j];todo.append(i)
assert len(pad)==len(nodes)
# Exact prior endpoint overlap.
a,b,c=F(189538541392331623,43960620846921441),-F(7214418020,43960620846921441),F(0);oldlo=a+b*h10+c*h165;oldhi=a+b*l10+c*l165
assert BH<oldlo<oldhi<F('4.312')
gaplo=oldlo-BH;gaphi=oldhi-BL
assert F('0.00020230497347798223')<gaplo<gaphi<F('0.00020230497347798224')
def inward(l,h,n=18):
    q=10**n;a=(l*q).__ceil__();b=(h*q).__floor__()
    return [f'{a//q}.{a%q:0{n}}',f'{b//q}.{b%q:0{n}}']
receipt=dict(literal_states=len(nodes),literal_edges=len(E),roots=roots,edges3=len(rows),strictly_smaller=len(smaller),ties=ties,exact=[str(v)for v in B],b_bounds=[str(BL),str(BH)],fixed_upper=str(fixed),fixed_decimal=float(fixed),smaller_upper=str(max(smaller)),gap_bounds=[str(gaplo),str(gaphi)],padding_hub=hub,padding_max=max(map(len,pad.values())),padding_states=len(pad),prior_bound=[str(a),str(b),str(c)],inner_interval=['4.311350055452570359','4.312'])
if __name__=="__main__": print(json.dumps(receipt,indent=2))
