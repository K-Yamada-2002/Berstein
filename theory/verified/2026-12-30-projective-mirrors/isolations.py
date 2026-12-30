from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json
root=Path(__file__).resolve().parent
P=(('321333','331233'),('32121333','33121233'),('33312333','33213333'))
B='3133'
def mat(w):
    a,b,c,d=1,0,0,1
    for q in map(int,w):a,b,c,d=b,a+q*b,d,c+q*d
    return a,b,c,d
def apply(w,x):
    a,b,c,d=mat(w)
    return (a*x+b)/(c*x+d)
def cyl(w):
    return tuple(sorted((apply(w,F(0)),apply(w,F(1)))))
m=cyl(B*24); M=cyl('1333'*24); r=cyl(B[::-1]*24)
def norm(iv):
    # In each parameter the expression is fractional-linear, so an
    # extremum occurs at a corner when the denominators are positive.
    out=[(u-a)*(1+c*b)/((b-a)*(1+c*u)) for u,a,b,c in product(iv,m,M,r)]
    return min(out),max(out)
def bans(name):
    return json.loads((root/'bans.json').read_text())[name]
def check(name):
    fs=bans(name); states={x[:i] for x in fs for i in range(len(x))}
    g={}
    for s in states:
        g[s]={}
        for d in '123':
            y=s+d
            if any(y.endswith(t) for t in fs):continue
            g[s][d]=max((x for x in states if y.endswith(x)),key=len)
    live=set(g)
    while 1:
        nxt={s for s in live if set(g[s].values())&live}
        if live==nxt:break
        live=nxt
    reachable={'3'}
    while True:
        nxt=reachable|{t for i in reachable for t in g[i].values() if t in live}
        if nxt==reachable:break
        reachable=nxt
    def follow(w,s='3'):
        for d in w:s=g[s][d]
        assert s in live
        return s
    def suffix(s,hi,n=80):
        w=''
        for j in range(n):
            order='123' if (hi==(j%2==0)) else '321'
            d=next(d for d in order if d in g[s] and g[s][d] in live)
            s=g[s][d];w+=d
        return w
    assert suffix('3',0)==B*20 and suffix('3',1)=='1333'*20
    assert follow(B)=='3' and all(follow(w)=='3' for pair in P for w in pair)
    @lru_cache(None)
    def hull(w):
        s=follow(w)
        a,b=norm(cyl(w+suffix(s,0))),norm(cyl(w+suffix(s,1)))
        return min(*a,*b),max(*a,*b)
    ans=[]
    for u,v in P:
        nu=norm(tuple(sorted(apply(u,x) for x in m)))
        nv=norm(tuple(sorted(apply(v,x) for x in m)))
        hlo,hhi=nu[0]+nv[0],nu[1]+nv[1]
        assert F(16,100)<hlo<hhi<F(17,100)
        stack=[('','')]; hits=set(); cuts=0; maxdepth=0; margin=None
        while stack:
            x,y=stack.pop();maxdepth=max(maxdepth,len(x)+len(y))
            a,b=hull(x);c,d=hull(y); sep=max(hlo-b-d,a+c-hhi)
            if sep>F(1,10**12):
                cuts+=1; margin=sep if margin is None else min(margin,sep);continue
            linked=next(((s,t) for s,t in ((u,v),(v,u)) if x.startswith(s) and y.startswith(t)),None)
            if linked:
                hits.add(linked);continue
            assert len(x)+len(y)<80,(name,u,v,x,y)
            # Split the larger exact outward hull; ties choose the first side.
            if b-a>=d-c:
                stack.extend((x+k,y) for k,t in g[follow(x)].items() if t in live)
            else:
                stack.extend((x,y+k) for k,t in g[follow(y)].items() if t in live)
        assert hits=={(u,v),(v,u)}
        ans.append({'P':u,'Q':v,'discarded':cuts,'maxdepth':maxdepth,'margin_floor_1e26':(margin*10**26)//1})
    return {'live':len(live),'reachable':len(reachable),'rows':ans}
print(json.dumps({k:check(k) for k in ('cp35','nine','low')},indent=2))
