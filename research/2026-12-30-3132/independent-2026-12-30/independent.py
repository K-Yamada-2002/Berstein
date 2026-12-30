from fractions import Fraction as Q
from itertools import product
from collections import deque
from math import isqrt
import json

J=(Q(1,4),Q(4,5))
B=Q(4126046,1000000)
C='313313'; V='21322132223122312'; P=V+C
R=V+'3'; RP='3133'; S=V+'312132'; SP='113231'
cuts=('31*1','21*1','31*22','121*22','321*23','221*23','3221*221','2221*2213','11221*2213','21221*2213','23122*122133','223122*1221321','223122*1221322')
more=('32*13','121*23','111*1','1*112')

def mat(w):
    a,b,c,d=1,0,0,1
    for q in map(int,w):
        a,b,c,d=b,a+b*q,d,c+d*q
    return a,b,c,d
def box(w,iv=J):
    a,b,c,d=mat(w)
    return tuple(sorted((a*x+b)/(c*x+d) for x in iv))

def direct(w):
    x,y=w.split('*')
    return 3+box(x[::-1])[0]+box(y)[0]
assert min(map(direct,cuts+more))>B
def sym(words):
    return set(words)|{x[::-1] for x in words}
F=sym([w.replace('*','3') for w in cuts])
def valid(w,F): return not any(t in w for t in F)
A=[ '13'+''.join(w) for w in product('123',repeat=4) ]
D=[ '2'+''.join(w) for w in product('123',repeat=5) ]
# Check every local bilateral concatenation, not separate arms.
bad=[]
min_alt=None
for a in A:
    if a=='133132': continue
    for d in D:
        w=a[::-1]+'3'+d
        if valid(w,F):
            h=3+box(a)[0]+box(d)[0]
            if min_alt is None or h<min_alt: min_alt=h
            assert h>B,(a,d,h)
            bad.append((a,d))
assert bad
# Explicit first deviation factors in the actual reading order.
for i in range(2,6):
    for d in '123':
        if d!='133132'[i]:
            F |= sym([d+'133132'[:i][::-1]+'32'])
F2=F|sym([w.replace('*','3') for w in more])
def graph(F):
    states={''}
    for x in F:
        states.update(x[:j] for j in range(1,len(x)))
    g={}
    for x in states:
        g[x]={}
        for d in '123':
            y=x+d
            if any(y.endswith(t) for t in F): continue
            g[x][d]=max((t for t in states if y.endswith(t)),key=len)
    live=set(states)
    while True:
        new={x for x in live if any(y in live for y in g[x].values())}
        if new==live: break
        live=new
    return g,live

def greedy(F,stem,smallest,n):
    g,live=graph(F);st=''
    for d in stem:
        st=g[st][d]
    assert st in live
    w=stem[1:]
    while len(w)<n:
        i=len(w)
        order='321' if ((i%2==0)==smallest) else '123'
        d=next(d for d in order if d in g[st] and g[st][d] in live)
        st=g[st][d];w+=d
    return w,len(g),len(live)
# For r, stem has the required initial 2; for s, forced exit at digit 20.
a,ns,nl=greedy(F,'32',True,200)
b,ms,ml=greedy(F2,'3'+P[:19]+'2',False,200)
assert a==(R+RP*100)[:200]
assert b==(S+SP*100)[:200]
# Prove infinite greedy by repeating state/parity once inside the period.
def orbit(F,stem,smallest,expected):
    g,live=graph(F);state=''
    for d in stem: state=g[state][d]
    i=len(stem)-1; seen={}
    while True:
        key=state,i%2
        if key in seen: return seen[key],i-seen[key]
        seen[key]=i
        order='321' if ((i%2==0)==smallest) else '123'
        d=next(d for d in order if d in g[state] and g[state][d] in live)
        assert d==expected[i]
        state=g[state][d];i+=1
r_cycle=orbit(F,'32',True,R+RP*100)
s_cycle=orbit(F2,'3'+P[:19]+'2',False,S+SP*100)
# Fully independent interval enclosure of named surds by rational periodic cylinder.
r=box(R+RP*24);s=box(S+SP*17);p=box(P*7)
assert r[1]<s[0]<s[1]<p[0]
f=C[1:]
def h(x,y):
    z=box(f,y)
    return 3+x[0]+z[0],3+x[1]+z[1]
T1=h(r,r);Tper=h(p,p);T2=h(box(P,s),s);T3=h(box(P*2,s),s);Ti=h(p,s)
assert T1[1]<Tper[0]<Tper[1]<T3[0]<T3[1]<Ti[0]<Ti[1]<T2[0]<T2[1]<B
_,_,fc,fd=mat(f)
_,_,ac,ad=mat(P)
assert Q(1,(fc+fd)**2)>Q(1,10000)
assert Q(1,fd**2)<Q(1,2)
assert Q(1,ad**2)<Q(1,10**17)
assert p[1]-s[0]<Q(1,10**15)
assert T2[1]-Tper[0]<Q(1,10**18)
# Increasing deviations within first20 after initial2.
margin=min(box(P[:i]+d)[0]-p[1] for i in range(1,20) for d in '123' if (d>P[i] if i%2 else d<P[i]))
assert margin>Q(1,10**13)
# Enumerate 32-radius windows from 1,2,3,4 core constructions and periodic tails.
# Compare complete finite patterns explicitly; each interface/inner region repeats for n>=3.
def max_other(n,stem,period,k):
    arm=stem+period*30
    seq=arm[::-1]+C+P*(n-1)+arm
    peak={len(arm)+23*i+j for i in range(n) for j in (0,5)}
    hh=[]
    for i in range(k,len(seq)-k):
        if i in peak or seq[i]!='3':continue
        hh.append(3+box(seq[i-k:i][::-1])[1]+box(seq[i+1:i+k+1])[1])
    assert max(hh)<Q(4125,1000)
    return len(hh),str(max(hh))
checks=[max_other(1,R,RP,16)]+[max_other(n,S,SP,10) for n in range(2,5)]
def trunc(iv,nd=72):
    scale=10**nd; a,b=[(q*scale)//1 for q in iv]; assert a==b
    return f'{a//scale}.{a%scale:0{nd}}'
print(json.dumps(dict(direct_bans=len(F),chain_bans=len(F2),bilateral_alternative_pairs=len(bad),min_alternative=str(min_alt),greedy_states=[ns,nl,ms,ml],cycles=[r_cycle,s_cycle],T1=trunc(T1),Tper=trunc(Tper),T2=trunc(T2),T3=trunc(T3),Tinfty=trunc(Ti),other_checks=checks),indent=2))
