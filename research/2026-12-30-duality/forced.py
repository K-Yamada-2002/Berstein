"""The narrowest single normalized cylinder in the limiting cp35 problem."""
from images import (Q, UNIT, model, hulls, nextstep, runs, sys)
import json


def reverse(g):
    edges=[[(a,k) for a,row in enumerate(g) for k,t in enumerate(row,1) if t==i]
           for i in range(len(g))]
    assert all(edges)
    # Enclose the smallest and largest past ending at each state.
    v=[((UNIT//4,(4*UNIT+4)//5),)*2]*len(g)
    for _ in range(74):
        def out(row):
            u=[]
            for bit,op in enumerate((min,max)):
                lo=op(UNIT**2//(k*UNIT+v[a][1-bit][1]) for a,k in row)
                hi=op(-((-UNIT**2)//(k*UNIT+v[a][1-bit][0])) for a,k in row)
                u.append((lo,hi))
            return tuple(u)
        v=list(map(out,edges))
    assert all(0<=z-w<1024 for row in v for w,z in row)
    return v


def width(r,m,h):
    # Q times r^2 p_r(F_m(z)) rounded down for the lower endpoint
    # of the enclosure of the minimum r. Here r is in units 1/UNIT.
    a,b,c,d=m
    def f(t):
        u,v=a*t+b*UNIT,c*t+d*UNIT
        return Q*r*r*u//(UNIT*(UNIT*v+r*u))
    x,y=map(f,h)
    return min(x,y),max(x,y)


def scaled(g,h,i,m,r,pad):
    a,b=width(r,m,h[i])
    if b-a+4<=2*pad:
        yield a-pad,b+pad
        return
    for _,j,p in nextstep(g,i,m):
        yield from scaled(g,h,j,p,r,pad)


def decimal(v):
    return (v-4)*10**16//Q,-((-(v+4)*10**16)//Q)


def result():
    g,o=model("cp35")
    h=hulls(g)
    b=reverse(g)
    m=1,0,0,1
    t=[]
    for i,p in enumerate(b):
        x,y=width(p[0][0],m,h[i])
        t.append((y-x,i))
    t.sort()
    assert t[0][1]==100 and t[1][0]-t[0][0]>8
    assert g[100]==[101,-1,-1] and g[101]==[-1,-1,54]
    info=dict(state=100,past=b[100][0],scale=UNIT,
              narrow=decimal(t[0][0]),runner=decimal(t[1][0]),other=t[1][1])
    return info,g,h,b[100][0][0]


if __name__=="__main__":
    info,g,h,r=result()
    if not sys.argv[1:]:
        print(json.dumps(info,indent=2))
    for digit in sys.argv[1:]:
        k=int(digit)
        assert 12<=k<=36
        v=runs(scaled(g,h,100,(1,0,0,1),r,Q>>(k+1)))
        a,b=width(r,(1,0,0,1),h[100])
        print(0,k,1,len(v))
        print("min",b-a,len(v),*(t for seg in v for t in seg))
