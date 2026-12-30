"""Explicit interval about a pair of all-2 arms. Use the strict three-ban cover."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
import json

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-28-projective"))
from cover import Table, adj, raw


def pull(c,h):
    # Pull back the cleared equation by the two chart inverses
    # after clearing denominators, in the common chart.
    a,b,k,d=c
    A,B,C,D=h
    def item(u,v,x,y):
        return u*(A*x+B*y)+v*(C*x+D*y)
    return (item(a,k,b,d),item(b,d,a,k),item(a,k,a,k),-item(b,d,b,d))


def check():
    table=Table()
    i=table.state("2222")
    assert i==3 and table.edges[i][1]==i
    assert table.grid==36 and table.width==12
    assert table.bans==["1313","3131","21312"]
    c=adj(table.charts[i])
    assert 2*c[3]>abs(c[2])
    unit=table.unit
    low=F(table.cuts[3],unit)
    assert F(table.cuts[12],unit)==F(1,2)
    cap=F(table.rho[i],unit)
    addresses=[]
    for flag in (0,1):
        for k in range(3,12):
            idx=table.address(i,i,flag,k)
            assert any(a<=8 and 28<=b for a,b in table.rows[idx])
            addresses.append(idx)
    r0,r1=F(413,1000),F(415,1000)
    a,b,k,d=raw("2222")
    assert a*d-b*k==1
    assert r0<F(b,d)<F(a+b,k+d)<r1
    # At alpha = sqrt(2)-1, bound p_r(alpha) for every r.
    l,u=F(41421,100000),F(41422,100000)
    assert (1+l)**2<2<(1+u)**2
    center=F(354,1000)
    dist=max(abs(v/(1+r*v)-center) for v in (l,u) for r in (r0,r1))
    assert dist<F(1,1000)
    probe=F(1,40)
    margin=F(1,50)
    assert 2*dist+margin<probe
    data=[]
    for sign,r,s,T,z in product((1,-1),(r0,r1),(r0,r1),(F(1,3),1),(-probe,probe)):
        h=center*(1+sign*T)+z
        p,q,g,w=pull(c,(s+sign*T*r-h*r*s,1-h*r,sign*T-h*s,-h))
        q*=sign
        g*=sign
        total=p+q
        assert total>0 and min(p,q)>low*total and abs(g)<cap*total
        bound=F(10,36)
        assert -total*bound+g*bound**2<w<total*bound+g*bound**2
        data.append((min(p,q)/total,abs(g)/total,abs(w)/total))
    assert (k+d)**2*margin.denominator<=85000
    return dict(rows=addresses,vertices=len(data),
                q_min=str(min(x for x,y,z in data)),q_need=str(low),
                g_max=str(max(y for x,y,z in data)),g_bound=str(cap),
                z_max=str(max(z for x,y,z in data)),
                distance=str(dist),radius="1/85000")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
