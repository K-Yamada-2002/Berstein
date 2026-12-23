"""Independent exact raw-string guards for Hazel + 13121123 & reversal."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from pathlib import Path
import json
base=Path(__file__).resolve().parent.parent/'2026-12-20-width'
raw=json.loads((base/'hazel.json').read_text())
bans=set(raw['bans'])|{'13121123','32112131'}
assert len(bans)==13 and bans=={w[::-1] for w in bans}
N=max(map(len,bans))-1
assert N==8
@lru_cache(None)
def bounds(w):
    if not w:return F(1,4),F(4,5)
    lo,hi=bounds(w[1:]); d=int(w[0])
    return 1/(d+hi),1/(d+lo)
def legal(w):return not any(b in w for b in bans)
def strings(n):return map(''.join,product('123',repeat=n))
contexts=[w for w in strings(N) if legal(w)]
assert all(any(legal(w+pad+'2'*(N+1)) for k in range(3) for pad in strings(k)) for w in contexts)
print('all',len(contexts),'contexts have an infinite sequel',flush=True)
# For an ordinary legal window, once each outward word has length N,
# more digits cannot create a ban reaching across the center.
# Raw greedy choices then maximize each tail, and the finite pad check
# ensures no greedy digit leads to a suffix without an infinite sequel.
def greedy_max(w,count=100):
    for _ in range(count):
        choices=[d for d in '123' if legal(w[-N:]+d)]
        w+=min(choices) if len(w)%2==0 else max(choices)
    return w

def exact_ordinary(cap):
    stack=[('','')]; visits=0; survivors=[]; upper=F(18,5)
    while stack:
        x,y=stack.pop(); visits+=1
        h=3+bounds(x)[1]+bounds(y)[1]
        if h<=cap: upper=max(upper,h); continue
        if len(x)==len(y)==N:
            X,Y=greedy_max(x),greedy_max(y)
            a=3+bounds(X)[0]+bounds(Y)[0]; b=3+bounds(X)[1]+bounds(Y)[1]
            survivors.append((x,y,a,b,X,Y))
            upper=max(upper,b)
            continue
        more_left=len(x)<N and (len(y)==N or bounds(x)[1]-bounds(x)[0]>=bounds(y)[1]-bounds(y)[0])
        for d in '123':
            w,z=(x+d,y) if more_left else (x,y+d)
            if legal(w[::-1]+'3'+z):stack.append((w,z))
    return visits,survivors,upper

# Use the claimed upper bound as the pruning threshold. All surviving
# windows are evaluated independently via literal bans and rational CFs.
tight=F('4.311667730243655665081344')
n,ss,h=exact_ordinary(tight)
print('exact max check',n,'survivors',len(ss),'bound passes',h<=tight,flush=True)
assert h<=tight
# Independent periodic maximizer: parent reports B algebraic, not needed
# for finite upper, but compare a known admissible exact greedy word.
p,q='11231323','121122131123'
for _ in range(100):p+='1323';q+='1323'
assert legal(p[::-1]+'3'+q)
lo=3+bounds(p)[0]+bounds(q)[0];hi=3+bounds(p)[1]+bounds(q)[1]
A,B,S,D=34140052,-1094661,10,7115212
assert A-D*lo>0 and (A-D*lo)**2>=B*B*S
assert A-D*hi>0 and (A-D*hi)**2<=B*B*S
assert lo>F('4.311667730243655665081343')
print('ordinary supremum lies in [4.311667730243655665081343,4.311667730243655665081344]',flush=True)

# Guard relative to the new root. Cover all cylinders of radius R
# with literal known marker/entry digits, and do not apply bans across
# the marker. Bound the unknown ends by [1/4,4/5].
def check(index,left,right,threshold,R):
    known={0:'3'}
    known.update({-i:d for i,d in enumerate(left,1)})
    known.update({i:d for i,d in enumerate(right,1)})
    if known.get(index,'3')!='3':return 0,[],F(18,5)
    stack=[('','')]; count=0; unc=[]; maxbound=F(18,5)
    while stack:
        x,y=stack.pop();count+=1
        h=3+bounds(x)[1]+bounds(y)[1]
        if h<=threshold:maxbound=max(maxbound,h);continue
        if len(x)==len(y)==R:
            unc.append((x,y,h));continue
        back=len(y)==R or (len(x)<R and bounds(x)[1]-bounds(x)[0]>=bounds(y)[1]-bounds(y)[0])
        pos=index-1-len(x) if back else index+1+len(y)
        for d in known.get(pos,'123'):
            l,r=(x+d,y) if back else (x,y+d)
            word=l[::-1]+'3'+r; start=index-len(l)
            # The marker never lies to the right of the candidate center
            # because we test both orientations, each with positive index.
            arms=[word] if start>0 else [word[:-start][::-1],word[1-start:]]
            if all(legal(arm) for arm in arms):stack.append((l,r))
    return count,unc,maxbound
for cap in ['4.311668']:
    H=F(cap); R=24
    result={}
    for label,left,right in [('ordinary','',''),('left','111111','1231'),('right','1231','111111')]:
        nums=range(1,R+1) if label!='ordinary' else [R+1]
        results=[check(k,left,right,H,R) for k in nums]
        result[label]={'visited':sum(r[0] for r in results),'unresolved':sum(len(r[1]) for r in results),'upper':str(max(r[2] for r in results))}
        if result[label]['unresolved']:
            print('counter-candidates', [(i, str(z[2])) for i,r in zip(nums,results) for z in r[1][:3]],flush=True)
    print('finite guard',cap,json.dumps(result),flush=True)
    assert all(v['unresolved']==0 for v in result.values())
# Sharper finite-audit bound: the upward decimal rounding of the
# exact thirteen-ban ordinary maximum itself is safe at this radius.
R=52; H=tight; stats={}
for label,left,right in [('ordinary','',''),('left','111111','1231'),('right','1231','111111')]:
    nums=range(1,R+1) if label!='ordinary' else [R+1]
    r=[check(k,left,right,H,R) for k in nums]
    assert all(not x[1] for x in r)
    stats[label]=[sum(x[0] for x in r),str(max(x[2] for x in r))]
bound=max(F(x[1]) for x in stats.values())
assert bound<H
print('radius-52 exact rounding guard',json.dumps(stats),'strict upper',bound)
# Physical root for the current exploratory 52-state table configuration.
# This is a coordinate calculation, not a closure claim.
import sys,math
sys.path.insert(0,str(base))
from chart import Chart,ratio_cuts,UNIT,digits
C=Chart(tuple(sorted(bans)),155,128,'2.42',memory=2,
        split=('11','12','21','111'),group='23')
assert C.n==52
def extreme(prefix,low):
    w=prefix
    for _ in range(110):
        opts=[x for x in '123' if legal(w[-N:]+x)]
        w+=max(opts) if low==(len(w)%2==0) else min(opts)
    return bounds(w)
def arm(w):
    m,M=extreme(w,True),extreme(w,False)
    return C.index[C.key(digits(w))],len(w)%2,m,M,(M[0]-m[1],M[1]-m[0]),w
x,y=sorted(map(arm,['111111','1231']),key=lambda x:x[-2][0],reverse=True)
i,p,m,M,u,w=x
j,q,a,A,v,z=y
lo,hi=v[0]/u[1],v[1]/u[0]
cuts=[F(t,UNIT) for t in ratio_cuts(C.width,1,C.scale)]
(k,)=[k for k in range(C.width) if cuts[k]<=lo<=hi<=cuts[k+1]]
row=(2*(i*C.n+j)+(p^q))*C.width+k
assert row==26805
bottom=(3+m[0]+a[0],3+m[1]+a[1])
top=(3+M[0]+A[0],3+M[1]+A[1])
coords=[]
for target in ['4.311667730243655665081344','4.311899782449943136','4.312']:
    t=F(target)
    q1=C.grid*(t-bottom[1])/(top[1]-bottom[0])
    q2=C.grid*(t-bottom[0])/(top[0]-bottom[1])
    assert math.floor(q1)==math.floor(q2)
    coords.append(math.floor(q1))
assert coords==[46,55,59]
print('exploratory 52-state entry row',row,'bin',k-C.width,'target cells',coords,
      'hull',float(bottom[0]),float(top[1]))
