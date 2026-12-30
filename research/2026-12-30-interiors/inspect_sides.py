"""Check the claimed ranges directly using the other cell implementation."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-28-projective"))
import planes

ID=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))


def prefix(w,x,y):
    for c in w[::-1]:
        x,y=y,int(c)*y+x
    return x,y


def position(word):
    signs=[]
    for b in (4,5):
        x,y=prefix(word,1 if b==4 else 4,b)
        for t in (-1,1):
            signs.append((x*300+(300+t)*y)**2>2*(300*y)**2)
    assert len(set(signs))==1
    return signs[0]


def state(w):
    assert set(w)<=set("123") and not any(q in "2"+w for q in planes.BANS)
    return max((i for i,a in enumerate(planes.LABELS) if ("2"+w).endswith(a)),
               key=lambda i:len(planes.LABELS[i]))


def arm(i,w,x,r,z):
    a,b,c,d=planes.charts[i]
    f,g=prefix(w,x*d-b,a-c*x)
    t=g+r*f
    return f-z*t,t


def equation(U,V,sign,k,t,r,s,z,w):
    i,j=state(U),state(V)
    n=(-1)**(len(U)+len(V))*sign
    def at(x,y):
        if k>=12:
            x,y=n*y,n*x
        a,b=arm(i,U,x,r,z)
        c,d=arm(j,V,n*y,s,w)
        return (-1)**len(U)*(n if k>=12 else 1)*(a*d+t*sign*b*c)
    h=at(0,0)
    p,q=at(1,0)-h,at(0,1)-h
    assert p+q>0
    row=(i,j,n,k) if k<12 else (j,i,n,23-k)
    return row,(p,q,at(1,1)-p-q-h,-h)


def check():
    masks,_=planes.load()
    groups=json.loads((HERE/"sides.json").read_text())["ranges"]
    lines=iter((HERE/"moves.txt").read_text().splitlines())
    n=0
    e=F("0.000001")
    R=F("0.414213562373")
    Z=F("0.353553390593")
    for sign,group in zip((-1,1),groups,strict=True):
        end=F(1,3)
        for interval in group:
            l,h=map(F,interval)
            assert l<=end<h<=1
            end=h
            m,u,v,k,a,b=next(lines).split()
            assert int(m)==sign and 0<=int(k)<24
            assert all(position(w)!=position("2"+w) for w in (u,v))
            for pre in ("","2"):
                for t,x,y,c,d in product((l,h),(-e,e),(-e,e),(-e,e),(-e,e)):
                    row,ray=equation(pre+u,pre+v,sign,int(k),t,R+x,R+y,Z+c,Z+d)
                    assert (int(a),int(b)) in masks[row]
                    assert all(planes.dot(f,ray)>=0
                               for f in planes.box(row,int(a),int(b),ID,True))
                    n+=1
        assert end==1
    assert next(lines,None) is None
    return n


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(check(),"signed vertices passed")
