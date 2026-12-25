"""A two-fold finite overlap which requires at least four changes on each arm."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from pathlib import Path
import sys
import json

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'redirection'))
from check import Range, cf

states = (HERE.parent/'order'/'x2').read_text().splitlines()[1:]
G = [tuple(map(int,row.split()[2:5])) for row in states]
# Only edges are used. The decimal columns in x2 are ignored.
A = '3312311331231221321'
B = '1333231123112312312'
u = '331231133123122212211322'
v = '133323112311231121222111113'
w = F('.258535')
low, high = F('.13280'), F('.13342')
q = 10**100
b = isqrt(2*q*q)-q
xi = Range(F(b,q),F(b+1,q))


def walk(a):
    i = 12
    for c in a:
        i = G[i][int(c)-1]
        assert i>=0
    return i


def check_graph():
    assert len(G)==17 and G[12][1]==12
    assert walk(A)==9 and walk(B)==7
    # Independently bound all local heights on the graph.
    def limits(rev):
        x = [Range(F(0),F(1)) for _ in G]
        for _ in range(32):
            t = [[] for _ in G]
            for i,a in enumerate(G):
                for d,j in enumerate(a,1):
                    if j<0:
                        continue
                    l,k = (j,i) if rev else (i,j)
                    t[l].append(cf(str(d),x[k]))
            x = [Range(min(v.lo for v in y),max(v.hi for v in y)) for y in t]
        return x
    r,l = limits(False),limits(True)
    assert all(d+l[i].hi+r[j].hi<F('4.09999') for i,a in enumerate(G)
               for d,j in enumerate(a,1) if j>=0)


@lru_cache(None)
def endpoint(i,small):
    digits = ''
    for _ in range(160):
        d = (max if small else min)(d for d,j in enumerate(G[i],1) if j>=0)
        digits += str(d)
        i=G[i][d-1]
        small = not small
    return cf(digits,Range(F(0),F(1)))


@lru_cache(None)
def ends(a):
    def term(small):
        z=cf(a,endpoint(walk(a),small))
        return z/(1+xi*z)
    lo,hi = term(True),term(False)
    return (hi,lo) if len(a)%2 else (lo,hi)


def leg(base,a):
    l,h=ends(base)
    x,y=ends(a)
    return (h-y)/(h-l),(h-x)/(h-l)


def cell(x,y):
    a,b=leg(A,x)
    c,d=leg(B,y)
    return (a+w*c)/(1+w),(b+w*d)/(1+w),b-a,w*(d-c)


def exclude(p,s):
    work=[(p,s)]
    n=0
    while work:
        x,y=work.pop()
        n+=1
        assert n<=1000
        a,b,i,j=cell(x,y)
        if a.lo>high or b.hi<low:
            continue
        if i.hi>=j.hi:
            work.extend((x+str(d),y) for d,t in enumerate(G[walk(x)],1) if t>=0)
        else:
            work.extend((x,y+str(d)) for d,t in enumerate(G[walk(y)],1) if t>=0)
    return n


def main():
    check_graph()
    assert len(A)==len(B)==19
    for z in ('212','213'):
        l,h,i,j=cell(A+'3',B+z)
        assert max(i.hi,j.hi)<F('.03')
        assert ((9*l+h)/10).hi<low and ((l+9*h)/10).lo>high
        assert cell(A,B+z)[2].lo>F('.03')
        assert cell(A+'3',B+z[:-1])[3].lo>F('.03')
    assert u.startswith(A[:-4]) and v.startswith(B[:-4])
    l,h,_,_ = cell(u,v)
    assert F('.132946')<l.lo<h.hi<F('.133242')
    assert low<l.lo and h.hi<high
    return dict(keep_left=exclude(A[:-3],''),keep_right=exclude('',B[:-3]),
                alternative=[u,v],original=[A,B])


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    print(json.dumps(main(),indent=2))
