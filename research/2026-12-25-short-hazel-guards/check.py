"""Independent direct ordinary-graph height guards for three shorter bans."""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict,deque
import sys,json
p=Path(__file__).resolve().parents[1]/"2026-12-20-width";sys.path.insert(0,str(p))
from chart import Chart,digits
from verify import Binding
from math import isqrt

cfg=json.load(open(p/'hazel.json'))
def matrix(w):
    a,b,c,d=1,0,0,1
    for x in w:a,b,c,d=b,a+x*b,d,c+x*d
    return a,b,c,d
# Rational arithmetic in Q(sqrt(10),sqrt(213)). Basis
# (1, sqrt(10), sqrt(213), sqrt(2130)); multiplication by bit masks.
def q(x):return (F(x),F(0),F(0),F(0))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def mul(x,y):
    z=[F(0)]*4
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            f=(10 if (i&j&1) else 1)*(213 if (i&j&2) else 1)
            z[i^j]+=a*b*f
    return tuple(z)
def scale(x,k):return tuple(a*k for a in x)
def neg(x):return scale(x,-1)
def div(x,y):
    # Invert via the three Galois conjugates.
    t=q(1)
    for k in (1,2,3):
        t=mul(t,tuple(-a if (i&k).bit_count()%2 else a for i,a in enumerate(y)))
    norm=mul(y,t);assert norm[0] and norm[1:]==q(0)[1:]
    return scale(mul(x,t),1/norm[0])
def exact(w):
    pref,period=w;a,b,c,d=matrix(period)
    disc=(d-a)**2+4*b*c
    for i,n in enumerate((1,10,213,2130)):
        k=isqrt(disc//n)
        if n*k*k==disc:break
    else:raise AssertionError("unexpected quadratic field")
    z=[F(0)]*4;z[0]=F(a-d,2*c);z[i]+=F(k,2*c)
    a,b,c,d=matrix(pref)
    return div(add(q(b),scale(z,a)),add(q(d),scale(z,c)))
def fmt(x):return [str(a)for a in x]
def interval(w):
    p,q=w;a,b,c,d=matrix((p+q*(1+160//len(q)))[:160])
    return tuple(sorted((F(b,d),F(a+b,c+d))))
def decimal_bound(f,digits,up=False):
    b=10**digits
    a=-(-f.numerator*b//f.denominator) if up else f.numerator*b//f.denominator
    return str(a//b)+'.'+str(a%b).zfill(digits)
def context_audit(c,root,bans):
    old=Chart(tuple(cfg['bans']),cfg['width'],cfg['grid'],cfg['scale'],
              split=tuple(cfg['split']),memory=cfg.get('memory',2),group='23')
    blocked=set()
    if '3211' in bans:blocked.add((20,1))
    if '21123' in bans and '31123' in bans:blocked.add((15,3))
    ost=old.edges[:len(old.reps)];nst=c.edges[:len(c.reps)]
    todo=deque((old.index[old.key(digits(w))],c.index[c.key(digits(w))])for w in root)
    seen=set()
    while todo:
        i,j=todo.popleft()
        if (i,j)in seen:continue
        seen.add((i,j))
        for d,k in enumerate(nst[j],1):
            q=ost[i][d-1]
            assert (k>=0)==(q>=0 and (i,d)not in blocked)
            if k>=0:todo.append((q,k))
    return dict(blocked=sorted([list(t)for t in blocked]),paired_states=len(seen))
def run(name,bans,root=("111111","1231"),band=None):
    c=Chart(tuple(cfg['bans']+bans),cfg['width'],cfg['grid'],cfg['scale'],
      split=tuple(cfg['split']),memory=cfg.get('memory',2),group='23')
    n=len(c.reps);adj=c.edges[:n]
    l,r=(c.index[c.key(digits(w))]for w in root)
    out=defaultdict(list);edges=[]
    for i,row in enumerate(adj):
        for d,j in enumerate(row,1):
            if j>=0:
                edges.append((i,d,j));out[('R',i)].append((d,('R',j)));out[('L',j)].append((d,('L',i)))
    for i,w,j in [(l,root[0][::-1]+'3'+root[1],r),(r,root[1][::-1]+'3'+root[0],l)]:
        cur=('L',i)
        for k,d in enumerate(w):
            nxt=('R',j) if k==len(w)-1 else ('S',i,k)
            out[cur].append((int(d),nxt));cur=nxt
    live=set(out)
    while True:
        new={i for i in live if any(j in live for d,j in out[i])}
        if live==new:break
        live=new
    def extreme(start,want_max=True):
        states=frozenset([start]);parity=0;seen={};word=[]
        while (states,parity)not in seen:
            seen[states,parity]=len(word)
            opts=[(d,j)for i in states for d,j in out[i] if j in live];assert opts
            digit=(min if ((parity==0)==want_max) else max)(d for d,j in opts)
            states=frozenset(j for d,j in opts if d==digit);word.append(digit);parity^=1
        k=seen[states,parity];return word[:k],word[k:]
    candidates=[]
    for i,d,j in edges:
        if d==3 and ('L',i)in live and ('R',j)in live:
            L,R=extreme(('L',i)),extreme(('R',j))
            a,b=interval(L);u,v=interval(R)
            candidates.append((3+b+v,3+a+u,i,j,L,R))
    candidates.sort(reverse=True);hi,lo,i,j,L,R=candidates[0]
    z=add(q(3),add(exact(L),exact(R)));ties=[]
    for u,v,i,j,lw,rw in candidates:
        if u<lo:break
        assert add(q(3),add(exact(lw),exact(rw)))==z
        ties.append([i,j])
    def prepend(w,p):return list(map(int,p))+w[0],w[1]
    if root==('111111','1231'):
        a=interval(prepend(extreme(('R',l),False),'213111111'))
        b=interval(prepend(extreme(('R',r),False),'1'))
        fixed=3+a[1]+b[1];assert fixed<lo
    else:
        assert '3' not in ''.join(root);fixed=F(4)
    # Find all2 state from explicit suffix 222222222222.
    end=c.index[c.key(digits('222222222222'))];assert adj[end][1]==end
    pads=[]
    for i in range(n):
        todo=deque([(i,'')]);seen={i}
        while todo:
            j,w=todo.popleft()
            if j==end:pads.append(w);break
            for d,k in enumerate(adj[j],1):
                if k>=0 and k not in seen:seen.add(k);todo.append((k,w+str(d)))
        else:raise AssertionError('no pad')
    data=dict(name=name,extra=bans,context_projection=context_audit(c,root,bans),ordinary=n,edges=len(edges),root=list(root),entry=[l,r],values=[[''.join(map(str,w))for w in t]for t in(L,R)],formula_basis=fmt(z),
        lower_decimal=decimal_bound(lo,60),upper_decimal=decimal_bound(hi,60,True),lower=str(lo),upper=str(hi),fixed_upper=str(fixed),max_pad=max(map(len,pads)),pads=pads,terminal=end,ties=ties)
    if band is not None:
        rows=['0 208']*(2*c.n*c.n*c.width);bind=Binding(c,rows)
        _,_,root_data=next(bind.bands(*root))
        rows[root_data['cell']]=f'{band[0]} {band[1]}'
        rlo,rhi,root_data=next(bind.bands(*root))
        assert hi+F(2,2**79)<rlo<rhi<=F('4.31180159050316831821970')
        data['conditional_band']=root_data
    return data
specs=[('short3211',['3211'],('111111','1231'),(76,84)),
       ('short21123',['21123','31123'],('111111','1231'),(76,84)),
       ('shortboth',['3211','21123','31123'],('111111','1231'),(0,84)),
       ('shortboth-low',['3211','21123','31123'],('112221','1211112'),(51,52)),
       ('shortboth-mid',['3211','21123','31123'],('112122','1212111'),(103,104)),
       ('shortboth-island',['3211','21123','31123'],('11212','12121'),(84,85))]
data=[run(*a)for a in specs]
assert data[0]['formula_basis']==data[1]['formula_basis']==fmt((F(6313,1118),F(-2,13),F(-5,86),F(0)))
assert all(x['formula_basis']==fmt((F(2201,731),F(0),F(65,731),F(0)))for x in data[2:])
print(json.dumps(data,indent=2))
