"""Outer cylinder sweep and point localization for the fixed C21 tangent sum."""
import json, argparse
from functools import lru_cache
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from collections import defaultdict

BANS = json.loads(Path(__file__).with_name('bans.json').read_text())
S=10**38
glo=(isqrt(5*S*S)-S)//2
ghi=glo+1
qlo=11458655349676919*S//10**16
qhi=qlo+S//10**16
C=tuple(sorted({w[:i] for w in BANS for i in range(len(w))},key=lambda w:(-len(w),w)))

@lru_cache(None)
def step(s,d):
    u=s+d
    if any(u.endswith(w) for w in BANS): return None
    return next(w for w in C if u.endswith(w))

assert all(any(step(s,d) is not None for d in '123') for s in C)
assert S//4*(3*S+4*S//5)<=S*S<=4*S//5*(S+S//4)
assert S+4*S//5 < 2*S+S//4

def mm(w):
    a,b,c,d=1,0,0,1
    for k in map(int,w):
        a,b,c,d=b,a+k*b,d,c+k*d
    return a,b,c,d

# Check exact ratio spans via CF denominator recurrences, at g's bracket.
u='122111112212122131111'+'2312'+'1'*6
v='1113211232132112111111'+'3'+'1'*8
_,_,c,d=mm(u); _,_,e,f=mm(v)
assert qlo*(e*ghi+f*S)**2 < S*(c*glo+d*S)**2
assert S*(c*ghi+d*S)**2 < qhi*(e*glo+f*S)**2
qlo=S*(c*glo+d*S)**2//(e*ghi+f*S)**2
qhi=-(-S*(c*ghi+d*S)**2//(e*glo+f*S)**2)

@lru_cache(None)
def context(w):
    if not w:return '111'
    s=context(w[:-1]); return None if s is None else step(s,w[-1])

@lru_cache(None)
def tail(s,small):
    t=''
    for _ in range(48):
        for d in ('321' if small else '123'):
            z=step(s,d)
            if z is not None: break
        t+=d; s=z; small=not small
    return t

def rational_boxes(w):
    abcd=mm(w); a,b,c,d=abcd
    vals=sorted([F(a+4*b,c+4*d),F(4*a+5*b,4*c+5*d)])
    return vals

def pointbound(w,exact):
    if exact:
        x,y=rational_boxes(w)
        return x*S//1,-(-y*S//1)
    a,b=S//4,4*S//5
    for d in reversed(w):
        j=int(d)*S
        a,b=S*S//(j+b),-(-S*S//(j+a))
    return a,b

def transform(x,g,up,exact=False):
    # H(x) increases in x and decreases in g on the invariant domain:
    # dH/dg=[-1-3g²+2gx-2g³x+g²x²-x²]/(1+gx)² < 0 via 2gx <= g²+x².
    if exact:
        a,b=F(x,S),F(g,S)
        n=(a-b)*(1+b*b)/(1+a*b)*S
        return -(-n//1) if up else n//1
    n=(x-g)*(S*S+g*g); d=S*(S*S+g*x)
    return -(-n*S//d) if up else n*S//d

@lru_cache(300000)
def side(i,w,hull,exact):
    s=context(w)
    assert s is not None
    if hull:
        l=pointbound(w+tail(s,len(w)%2==0),exact)[0]
        h=pointbound(w+tail(s,len(w)%2==1),exact)[1]
    else: l,h=pointbound(w,exact)
    l,h=transform(l,ghi,False,exact),transform(h,glo,True,exact)
    if i:
        l,h=min(l*qlo,l*qhi)//S,-(-max(h*qlo,h*qhi)//S)
    return l,h

@lru_cache(300000)
def opts(w):
    return tuple(w+d for d in '123' if step(context(w),d) is not None)

def boxes(L,U,scale,cap,hull,exact,root=('2','1'),split='width',max_depth=120):
    todo=[root]; visits=0
    while todo:
        w,z=todo.pop();visits+=1
        a,b=side(0,w,hull,exact); c,d=side(1,z,hull,exact)
        if b+d<L or a+c>U: continue
        if max(b-a,d-c)<=scale or len(w)+len(z)>=max_depth:
            yield max(L,a+c),min(U,b+d),w,z
            continue
        if visits>cap: raise RuntimeError(('cap',visits,len(todo)))
        i=int(b-a<d-c) if split=='width' else int(len(w)>len(z))
        todo.extend(((w,j) for j in opts(z)) if i else ((j,z) for j in opts(w)))

def sweep(L,U,scale,cap,hull,exact,root=('2','1')):
    e=defaultdict(int); e[L]+=0;e[U]+=0
    n=0
    for a,b,w,z in boxes(L,U,scale,cap,hull,exact,root=root):
        e[a]+=1;e[b]-=1;n+=1
    xs=sorted(e);active=0;mass=defaultdict(int);low=[]
    for x,y in zip(xs,xs[1:]):
        active+=e[x];mass[active]+=y-x
        if active<=3:
            if low and low[-1][0]==active and low[-1][2]==x:
                low[-1][2]=y
            else:
                low.append([active,x,y])
    low=sorted(low,key=lambda t:(t[0],t[1]-t[2],t[1]))
    return dict(n=n,mass=dict(sorted(mass.items())[:12]),low=low[:96])

def inward(x):return int(F(x)*S)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('scale');p.add_argument('--lo',default='-.281872')
    p.add_argument('--hi',default='-.015696');p.add_argument('--raw',action='store_true')
    p.add_argument('--exact',action='store_true');p.add_argument('--cap',type=int,default=2000000)
    a=p.parse_args()
    print(json.dumps(sweep(inward(a.lo),inward(a.hi),inward(a.scale),a.cap,not a.raw,a.exact)))
