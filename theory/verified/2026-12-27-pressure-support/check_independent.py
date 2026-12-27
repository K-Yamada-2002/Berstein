from fractions import Fraction as Q
from itertools import product
import json
J=(Q(263,1000),Q(792,1000))
def matrix(w):
    a,b,c,d=1,0,0,1
    for k in map(int,w): a,b,c,d=b,a+k*b,d,c+k*d
    return a,b,c,d
def span(w):
    a,b,c,d=matrix(w)
    return tuple(sorted((a*x+b)/(c*x+d) for x in J))
def cap(w,r=31):
    return max([2+2*J[1]]+[3+span(w[max(0,i-r):i][::-1])[1]+span(w[i+1:i+1+r])[1] for i,d in enumerate(w) if d=='3'])
def invariant():
    a,b=[span(x) for x in '13']; x=span('2')
    assert J[0]<=b[0]<=b[1]<x[0]<=x[1]<a[0]<=a[1]<=J[1]
    return str(min(a[0]-x[1],x[0]-b[1]))
low='131 2313 3132 21323 32312'.split(); high='1313 3131'.split()
for bans,bound in [(low,Q('4.116')),(high,Q('4.32')),(low+['21322','22312'],Q('4.103'))]:
    for w in bans:
        assert max(3+span(w[:i][::-1])[0]+span(w[i+1:])[0] for i,d in enumerate(w) if d=='3')>bound
basic={w:str(cap(w+'2'*60)) for w in ('1133','23111','2133','331','')}
assert all(Q(x)<Q('4.082') for x in basic.values())
comparisons=0
for first,p,up,forced in [('1','1133',False,'113'),('2','23111',True,'231'),('2','2133',False,'213'),('3','331',True,'331')]:
    # Compare actual full bridge; check far-side first-digit hull as well.
    lo,hi=span(p+'2'*60)
    other={'1':'2','3':'2'}.get(first, '1' if up else '3')
    if up: assert hi<span(other)[0]
    else: assert lo>span(other)[1]
    for suffix in product('123',repeat=2):
        w=first+''.join(suffix)
        if w==forced: continue
        a,b=span(w)
        assert b<lo if up else a>hi
        comparisons+=1
periods={}
for name,prefix,p,suffix,bans,bound,maximize in [('low1','','113231','1132',low,Q('4.082'),False),('low3','','3313','3',low,Q('4.082'),True),('high2','','2313','2',high,Q('4.217'),True),('high3','3313','2313','2',high,Q('4.217'),True)]:
    w=prefix+p*60+suffix
    h=cap(w)
    assert h<bound
    # All radius-31 windows at either boundary and through entire period
    # must already occur at n=60, since >= 240 periodic digits.
    assert 60*len(p)>=2*31+len(p)
    def digit(i): return prefix[i] if i<len(prefix) else p[(i-len(prefix))%len(p)]
    long=''.join(digit(i) for i in range(512))
    assert not any(b in long for b in bans)
    maxlen=max(map(len,bans))
    # Independent lexicographic extrema: verify even and odd positions until end state repeats;
    # any legal preferable alternative would have made chosen infinite sequence non-extremal.
    for i in range(1, len(prefix)+2*len(p)+maxlen+2):
        chosen=int(digit(i)); pref=long[max(0,i-maxlen+1):i]
        order=sorted(range(1,4), reverse=(maximize if i%2 else not maximize))
        for d in order[:order.index(chosen)]:
            assert any((pref+str(d)).endswith(b) for b in bans)
    periods[name]={'cap':str(h),'greedy_positions':len(prefix)+2*len(p)+maxlen+1}
# Branch-scale sum comparison using integer upper bounds with denominator 10^9.
N=10**9
def ub(d):
    a,b=0,N
    while b-a>1:
        u=(a+b)//2
        if u**25*d**8>=N**25: b=u
        else: a=u
    return b
rates=[]
for pair in [('113','231'),('213','331')]:
    d=[matrix(w)[1]+4*matrix(w)[3] for w in pair]
    assert sum(ub(x//4) for x in d)<N
    rates.append({'pair':pair,'scale_numerators':d,'upper_weight':sum(ub(x//4) for x in d)})
D=Q(199,282); sig=Q(4,25)
def exponent(D,sig):
    A=2*D+D*(2*D-1)/(1-D-sig); G=1+(2*D-1)/(1-D-sig)
    assert 0<A<=G
    return [str(A),str(G)]
assert exponent(D,sig)==['3383/947','3847/947']; assert exponent(Q(327,500),0)==['327/173','327/173']
print(json.dumps(dict(digit_gap=invariant(),basic_caps=basic,bridge_caps=periods,comparisons=comparisons,branch_rates=rates,exponents=[exponent(D,sig),exponent(Q(327,500),0)]),indent=2))
