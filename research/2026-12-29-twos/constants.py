"""Rational constants for a long run of twos in one arm."""
from fractions import Fraction as F
from math import isqrt

S = 2**32
Q = 2**40
N,W,D = 42,419,208
O = 16


def lower(a):
    return int(a*S//1)


def upper(a):
    return -lower(-a)


def shape(r,d=2):
    return 1/(d+r)


def twos(n):
    a,b = F(0),F(1)
    for _ in range(n):
        a,b = shape(b),shape(a)
    return a,b


class Chart:
    def __init__(self,root):
        with (root/"chart").open() as src:
            assert tuple(map(int,next(src).split()))==(N,W,D,64,Q)
            states = [list(map(int,next(src).split())) for _ in range(N)]
            cuts = list(map(int,next(src).split()))
        assert len(cuts)==W*64+1 and cuts[-1]==Q
        assert all(a<b for a,b in zip(cuts,cuts[1:]))
        self.cuts = [F(c,Q) for c in cuts[::64]]
        assert self.cuts[0]>F(88,1000)
        self.next = [v[:3] for v in states]
        self.box = [tuple(F(a,Q) for a in v[3:]) for v in states]
        for r,t,m,n,u,v in self.box:
            assert 0<=r<t<=1 and 0<m<=n<u<=v<1 and u-n>F(23,1000)
        assert self.next[O][1]==O

    def place(self,i,r,t,x,y):
        # Actual x lies in [x,y] AND in the hull of vertex i.
        _,_,m,n,u,v = self.box[i]
        a = max(0,x-n)*(1+r*u)/((v-m)*(1+r*y))
        b = max(0,y-m)*(1+t*v)/((u-n)*(1+t*x))
        return lower(a),upper(min(1,b))

    def edge(self,i,d,r=None,t=None,pieces=32):
        j = self.next[i][d-1]
        assert 0<=j<34
        a,b,m,n,u,v = self.box[i]
        _,_,x,y,z,w = self.box[j]
        if r is None:
            r,t = a,b
        assert 0<=r<=t<=1
        p,h = self.place(i,r,t,shape(w,d),shape(z,d))
        q,k = self.place(i,r,t,shape(y,d),shape(x,d))
        # p and q are lower bounds on the lower and upper ends.
        assert 0<=p<q<=S and 0<=h<k<=S
        scale = (t-r)/pieces
        al,be = S,0
        for j in range(pieces):
            l = r+j*scale
            f = l+scale
            lo = (z-y)*(1+l*m)*(1+l*u)/((v-m)*(d+f+y)*(d+f+w))
            hi = (w-x)*(1+f*n)*(1+f*v)/((u-n)*(d+l+x)*(d+l+z))
            al,be = min(al,lower(lo)),max(be,upper(hi))
        assert 0<al<=be
        return p,q,h,k,al,min(be,S)

    def data(self,previous,following):
        r,t = twos(previous)
        x,y = twos(following)
        m,n = self.box[O][2],self.box[O][5]
        assert m<x<y<n
        al,be = self.place(O,r,t,x,y)
        a,b = self.edge(O,2,r,t)[4:]
        assert S<6*a<=6*b<2*S
        return a,b,al,be

    def seed(self):
        # Starting near the fixed past and forward value.
        cell = isqrt(2*Q*Q)-Q
        r,t = F(cell,Q),F(cell+1,Q)
        assert r<twos(17)[0]<twos(17)[1]<t
        a,b,m,n,u,v = self.box[O]
        assert a<r<t<b
        l,h = self.place(O,r,t,r,t)
        assert F(326,1000)<F(l,S)<=F(h,S)<F(327,1000)
        # Actual width divided by the coefficient and lambda^(-2m).
        assert (u-n)*(1+r*r)**2/((1+t*n)*(1+t*v)*(1+t*t)**2)>F(35,100)
        assert (v-m)*(1+t*t)**2/((1+r*m)*(1+r*u)*(1+r*r)**2)<F(36,100)
        assert F(10**20*49,1200) > F(17,10)*(2+t)**48
        assert F(17,10)*10**13*(1+r*r)**2 > (1+t)**2*(2+t)**34
        return cell,l,h

    def past(self):
        step = self.next[:34]
        prev = [(F(0),F(1))]*34
        for _ in range(20):
            layer = [[] for _ in prev]
            for i,row in enumerate(step):
                for d,j in enumerate(row,1):
                    if j>=0:
                        layer[j].extend(shape(x,d) for x in prev[i])
            prev = [(min(a),max(a)) for a in layer]
        for i,row in enumerate(step):
            r,t = self.box[i][:2]
            assert r<=prev[i][0]<=prev[i][1]<=t
            for d,j in enumerate(row,1):
                if j>=0:
                    a,b = self.box[j][:2]
                    assert a<=shape(t,d)<=shape(r,d)<=b

        # Bounds in the seed argument.
        r,t = F(self.seed()[0],Q),F(self.seed()[0]+1,Q)
        assert F(35,36)>F(2,5)*(2+t)
        assert (3+t)**31<(2+r)**61
        assert (1+t)<F(9,1000)*(2+r)**6
        assert F(88*23,1000**2*8)>F(9,1000)**2*(2+t)
        assert 10**33<2**110
        e = F(1,10**20)
        assert (1+r+2*e)**2<2<(1+t-2*e)**2
        assert (1+t+t*t)/(1-t*e)<F(8,5)
        assert (1-e-e*e)/(1+t*e)**2>F(99,100)
