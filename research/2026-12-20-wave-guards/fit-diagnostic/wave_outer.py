"""Finite exact outer cover of guarded central values for six fixed roots."""
from functools import cache
from fractions import Fraction as Q
import json,sys
from inspect_wave import c,ROLES,LOW
from chart import cf_matrix

unit=1<<80
L=c.lg
def matrix(w):
    b,a,d,c=cf_matrix(w)
    return a,b,c,d
@cache
def suffix(st,minimize):
    return matrix(L.extremal_tail(st,minimize).digits(28))

def combine(a,b):
    p,q,r,s=a;t,u,v,w=b
    return (p*t+q*v,p*u+q*w,r*t+s*v,r*u+s*w)
def round_out(a,side):
    p,q,r,s=a
    x,y=q*unit,s;p2,q2=(p+q)*unit,r+s
    if side:return min(x//y,p2//q2)
    return max((x+y-1)//y,(p2+q2-1)//q2)
@cache
def hull(w):
    p=tuple(map(int,w))
    st=L.scan(p)
    if st is None:return
    mat=matrix(p)
    parity=len(w)%2
    return tuple(round_out(combine(mat,suffix(st,bool(x)!=bool(parity))),x) for x in (True,False))
def roots_cover(roots,lo,hi,tol,cap):
    pieces=[]
    stats={}
    def bounds(w,v):
        a,b=hull(w),hull(v)
        if a is None or b is None:return
        return 3*unit+a[0]+b[0],3*unit+a[1]+b[1],a[1]-a[0]>=b[1]-b[0]
    for root in roots:
        todo=[tuple(root.split('/'))]
        visits=out=depth=0
        limited=False
        while todo:
            w,v=todo.pop(); visits+=1
            q=bounds(w,v)
            if q is None:continue
            a,b,l=q
            if a>hi or b<lo:continue
            if b-a<=tol or visits>=cap:
                pieces.append((max(lo,a),min(hi,b)))
                depth=max(depth,len(w)+len(v));out+=1
                limited|=b-a>tol
            elif l:
                todo.extend((w+d,v) for d in "123")
            else:todo.extend((w,v+d) for d in "123")
        stats[root]=[visits,out,depth,limited]
    f=lo;gaps=[]
    for a,b in sorted(pieces):
        if f<a:gaps.append((f,a))
        f=max(b,f)
    if f<hi:gaps.append((f,hi))
    if gaps:
        a,b=max(gaps,key=lambda z:z[1]-z[0])
        gap=dict(low=str(Q(a,unit)),high=str(Q(b,unit)),width=float(Q(b-a,unit)))
    else:gap=None
    return dict(roots=stats,gaps=len(gaps),largest=gap)

if __name__ == '__main__':
    if len(sys.argv)<4:raise SystemExit('wave_outer.py lo hi tol [roots...]')
    lo,hi,tol=map(Q,sys.argv[1:4]);assert lo<hi and tol>0
    roots=sys.argv[4:] or ROLES
    for root in roots:
        for arm in root.split('/'):
            for w in (arm,arm+'1',arm+'2',arm+'3'):
                b=hull(w)
                ref=L.hull_outer(map(int,w),28)
                if ref is None:
                    assert b is None
                else:
                    l,h=ref
                    assert Q(b[0],unit)<=l<Q(b[0]+1,unit)
                    assert Q(b[1]-1,unit)<h<=Q(b[1],unit)
    result=roots_cover(roots,-int((-lo*unit)//1),int(hi*unit//1),max(1,int(tol*unit//1)),200000)
    print(json.dumps(dict(window=[str(lo),str(hi)],tolerance=str(tol),result=result),indent=2))
