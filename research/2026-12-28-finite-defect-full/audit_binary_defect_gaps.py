"""Exact independent audit of two bounded-defect gaps, including single 3."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from decimal import Decimal,localcontext
from pathlib import Path
import json
N=1<<120
@lru_cache(None)
def mat(w):
    a,b,c,d=1,0,0,1
    for k in reversed(w):
        a,b,c,d=c,d,a+int(k)*c,b+int(k)*d
    assert abs(a*d-b*c)==1
    return a,b,c,d
def add(u,v):return u[0]+v[0],u[1]+v[1]
def sub(u,v):return u[0]-v[0],u[1]-v[1]
def sign(u):
    a,b=u
    if a>=0 and b>=0:return int(a>0 or b>0)
    if a<=0 and b<=0:return -int(a<0 or b<0)
    s=a*a-3*b*b
    return (1 if a>0 else -1)*(1 if s>0 else -1 if s<0 else 0)
def cmp(u,v):return sign(sub(u,v))
def cast(u):
    # Rigorous rational bracket using sqrt(3).
    s=isqrt(3*N*N);assert s*s<3*N*N<(s+1)**2
    a,b=u;z,w=a+b*F(s,N),a+b*F(s+1,N)
    return min(z,w),max(z,w)
def apply3(w,z):
    A,B,C,D=mat(w);a,b=z
    u,v=A*a+B,A*b;x,y=C*a+D,C*b
    den=x*x-3*y*y
    return (u*x-3*v*y)/den,(v*x-u*y)/den
LO,HI=(F(-1,2),F(1,2)),(F(-1),F(1))
assert apply3('2',HI)==LO and apply3('1',LO)==HI
assert cmp(LO,HI)<0
assert cmp(apply3('2',LO),HI)<0 and cmp(apply3('1',HI),LO)>0
@lru_cache(None)
def span(w):
    a,b=apply3(w,LO),apply3(w,HI)
    return (a,b) if cmp(a,b)<0 else (b,a)
def gap_check(lo,hi):
    Q=(F(3),F(0));todo=[('','')];visited=low=high=depth=0
    while todo:
        u,v=todo.pop();visited+=1
        a,b=span(u);c,d=span(v)
        l=add(add(a,c),Q);h=add(add(b,d),Q)
        if cmp(h,lo)<=0:low+=1;continue
        if cmp(l,hi)>=0:high+=1;continue
        depth=max(depth,len(u),len(v));assert depth<30 and visited<100000
        # Different audit split policy: keep literal lengths balanced.
        if len(u)<=len(v):todo.extend((u+k,v)for k in '12')
        else:todo.extend((u,v+k)for k in '12')
    assert visited==2*(low+high)-1
    return dict(nodes=visited,below=low,above=high,max_branch_length=depth)
def exact_pair_bound(pair,upper):
    a,b=span(pair[0]);c,d=span(pair[1]);return add((F(3),F(0)),add(b,d) if upper else add(a,c))
def tail2(w):
    a,b,c,d=mat(w);s=isqrt(2*N*N)
    vals=[(a*t+b)/(c*t+d)for t in (F(s,N)-1,F(s+1,N)-1)]
    return min(vals),max(vals)
def witness(u,v,lo,hi,r):
    w=u[::-1]+'3'+v
    assert max(i+1 for a in (u,v)for i,c in enumerate(a)if c=='3')==r
    central=None;comp=[]
    for i,j in enumerate(w):
        if j!='3':continue
        a,b=tail2(w[:i][::-1]);c,d=tail2(w[i+1:]);box=(3+a+c,3+b+d)
        if i==len(u):central=box
        else:comp.append(box[1])
    assert central and comp
    assert cast(lo)[1]<central[0]<=central[1]<cast(hi)[0]
    assert max(comp)<central[0]
    with localcontext() as ctx:
        ctx.prec=60
        val=lambda x:str(Decimal(x.numerator)/Decimal(x.denominator))
        return dict(arms=[u,v],radius=r,central=[val(x)for x in central],rivals_upper=val(max(comp)))
def main():
    rows=[json.loads(l)for l in Path('binary-two-gaps.jsonl').read_text().splitlines()]
    witnesses=[('12313221','111111111211',5),('121123112121121221112','112312111122112211211',6)]
    out=[]
    for row,(u,v,r) in zip(rows,witnesses):
        assert row['closed']
        lo=tuple(map(F,row['lower']['exact']));hi=tuple(map(F,row['upper']['exact']))
        assert cmp(lo,hi)<0
        assert exact_pair_bound(row['lower']['outward'],True)==lo
        assert exact_pair_bound(row['upper']['outward'],False)==hi
        # Previous independently audited restricted nonbinary gaps:
        if r==5:
            oldlo=(F(8076578,1872133),F(-2746,1872133))
            oldhi=(F(10455,2442),F(43,2442))
            assert cmp(oldlo,lo)<0 and cmp(hi,oldhi)<0
        else:
            assert F('4.311743')<cast(lo)[0]<cast(hi)[1]<F('4.311746')
        out.append(dict(target=row['q'],radius_excluded=r-1,bounds=[row['lower'],row['upper']],audit=gap_check(lo,hi),escape=witness(u,v,lo,hi,r)))
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
