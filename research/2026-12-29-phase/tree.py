"""Propagate squared-height intervals through a pair of Farey trees."""
from phase import *


@lru_cache(None)
def meet(x,y):
    # One lower hole at x, one upper hole at y on the same arm.
    p,q = x
    r,s = y
    m = r*q-p*s
    assert m>0
    n = q*q+s*s-m*m
    return F(4,q*q) if n<=0 else F(4,q*q)+F(n*n,(q*s*m)**2)


@lru_cache(None)
def cross(digit,x,y,sign):
    # sign +1 for upper bounds, -1 for lower bounds.
    p,q = x
    r,s = y
    m = digit*q*s+p*s+r*q
    n = m*m
    return F(n*n-2*sign*n*(q*q+s*s)+(s*s-q*q)**2,n*(q*s)**2)


def mediant(arm):
    (p,q),(r,s) = arm[0][-1],arm[1][-1]
    return p+r,q+s


def leaves(i,Q):
    (a,_),(_,b) = map(bracket,gap(i))
    total = 0
    start = ((0,1),),((1,1),)
    results = []

    def visit(e,x,y,l,h,first):
        nonlocal total
        total += 1
        if l>h:
            return
        k = mediant(x)
        z = mediant(y)
        if k[1]>z[1]:
            x,y,k = y,x,z
        q = k[1]
        assert first<=q
        if first<q:
            results.append((first,min(q-1,Q),l,h))
        if q>Q:
            return
        low,high = x
        l1 = max([l]+[meet(p,k) for p in low])
        h1 = min([h]+[cross(e,k,p,1) for p in y[1]])
        visit(e,(low,high+(k,)),y,l1,h1,q)
        l2 = max([l]+[meet(k,p) for p in high]+[cross(e,k,p,-1) for p in y[0]])
        visit(e,(low+(k,),high),y,l2,h,q)
    for e in (3,4):
        lo,hi = start[0][0],start[1][0]
        l = max(a*a,meet(lo,hi),cross(e,lo,lo,-1))
        h = min(b*b,cross(e,hi,hi,1))
        visit(e,start,start,l,h,1)
    return total,results


def merged(sections):
    out = []
    for l,h in sorted(sections):
        if not out or out[-1][1]<l:
            out.append((l,h))
        elif h>out[-1][1]:
            out[-1] = out[-1][0],h
    return out


def sweep(i,Q):
    nodes,rows = leaves(i,Q)
    events = {}
    for j,(first,last,*_) in enumerate(rows):
        events.setdefault(first,[]).append((1,j))
        events.setdefault(last+1,[]).append((-1,j))
    up = set()
    values = []
    for k in sorted(events):
        for v,j in events[k]:
            if v>0:
                up.add(j)
            else:
                up.remove(j)
        if k>Q:
            assert not up
            break
        parts = merged(rows[j][2:] for j in up)
        if not values or parts!=values[-1][1]:
            values.append((k,parts))
    return nodes,len(rows),values
