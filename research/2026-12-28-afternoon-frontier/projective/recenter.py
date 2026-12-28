"""Compute auxiliary projective chart coordinates from literal future extrema.
Charts are rational, with the same lower-row ratio as the verified base
chart, and are remapped by affine normalization of actual hull endpoints.
This is a new candidate chart, not inherited proof.
"""
from fractions import Fraction as F
from screen import chart,exval
def extremal(E,i,maximum,n=120):
    todo={i};out=[]
    for k in range(n):
        z=[(d,j)for u in todo for d,j in E[u]]
        assert z
        d=(min if maximum==(k%2==0) else max)(d for d,j in z)
        out.append(d);todo={j for e,j in z if e==d}
    return exval(out)
def modify(t,radius=1):
    _,_,live,edges,_=chart(t.bans)
    l0,_,_,_,_=chart(t.bans)
    new=[];rr=[];log=[]
    for i,w in enumerate(t.labels):
        idx=l0.index(w);assert idx in live
        a,b,c,d=t.charts[i]
        p,q=extremal(edges,idx,False),extremal(edges,idx,True)
        assert p[1]<q[0]
        def C(x):return F(a*x+b,c*x+d)
        left=C(p[0]);right=C(q[1]);mid=(left+right)/2;width=right-left
        assert width>0
        # Round transformed numerator entries to nearest integer.
        a0=round((a-mid*c)/width);b0=round((b-mid*d)/width)
        def N(x):return F(a0*x+b0,c*x+d)
        assert a0*d-b0*c>0 and c>=0 and d>0
        assert N(F(1,4))<F(-50001,100000) and N(F(4,5))>F(50001,100000)
        assert abs(N(p[0])+F(1,2))<F(1,10**8) and abs(N(q[1])-F(1,2))<F(1,10**8)
        rho=max(1,round(t.rho[i]*(width if radius==1 else 1)*F(101,100)))
        assert 50*rho*10001 <t.unit*10000
        new.append((a0,b0,c,d));rr.append(rho)
        log.append(dict(label=w,old_scale=float(width),min=str(p[0]),max=str(q[1]),new_map=[a0,b0,c,d],radius=rho))
    t.charts=new;t.rho=rr
    return log
