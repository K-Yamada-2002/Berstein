"""Exact rational convex polyhedral clipping in 3D.

Closed residual pieces represent a possibly larger version of the
uncovered set; lower-dimensional fragments can be ignored when checking
that finitely many closed covers fill a full-dimensional parent polytope.
"""
from fractions import Fraction as F
from itertools import product

def ev(h,p):return h[0]*p[0]+h[1]*p[1]+h[2]*p[2]+h[3]
def add(h,g):return tuple(x+y for x,y in zip(h,g))
def scale(h,t):return tuple(x*t for x in h)
def subtract(h,g):return add(h,scale(g,-1))
def outer2d(points,axis):
    # drop coordinate axis on which plane normal is nonzero, so projection
    # is injective on the plane. Monotone chain, no floating ordering.
    ij=[i for i in range(3) if i!=axis]
    P=sorted(set(points),key=lambda p:(p[ij[0]],p[ij[1]]))
    def cross(a,b,c):
        i,j=ij
        return (b[i]-a[i])*(c[j]-a[j])-(b[j]-a[j])*(c[i]-a[i])
    H=[]
    for p in P:
        while len(H)>=2 and cross(H[-2],H[-1],p)<=0:H.pop()
        H.append(p)
    if len(P)<3:return ()
    R=[]
    for p in reversed(P):
        while len(R)>=2 and cross(R[-2],R[-1],p)<=0:R.pop()
        R.append(p)
    return tuple(H[:-1]+R[:-1]) if len(H)+len(R)>4 else ()
def uniq(seq):
    out=[]
    for p in seq:
        if not out or p!=out[-1]:out.append(p)
    if len(out)>1 and out[0]==out[-1]:out.pop()
    return tuple(out)

class Poly:
    def __init__(self,faces):self.faces=tuple(faces);self.vertices=tuple(set(p for f in faces for p in f))
    @staticmethod
    def box(bounds):
        fs=[]
        for axis in range(3):
            other=[i for i in range(3) if i!=axis]
            for z in bounds[axis]:
                face=[]
                for a,b in ((0,0),(0,1),(1,1),(1,0)):
                    p=[None]*3;p[axis]=z;p[other[0]]=bounds[other[0]][a];p[other[1]]=bounds[other[1]][b]
                    face.append(tuple(p))
                fs.append(tuple(face))
        return Poly(fs)
    def clip(self,h):
        """Keep h(p)>=0, ignoring a result of empty interior."""
        vals={p:ev(h,p) for p in self.vertices}
        if min(vals.values())>=0:return self
        if max(vals.values())<=0:return None
        fs=[];cap=[]
        for face in self.faces:
            new=[]
            for a,b in zip(face,face[1:]+face[:1]):
                A,B=vals[a],vals[b]
                if A>=0:
                    new.append(a)
                    if A==0:cap.append(a)
                if A*B<0:
                    t=A/(A-B);p=tuple((1-t)*x+t*y for x,y in zip(a,b))
                    assert ev(h,p)==0
                    cap.append(p);new.append(p)
            new=uniq(new)
            if len(set(new))>=3:fs.append(new)
        axis=next(i for i in range(3) if h[i])
        c=outer2d(cap,axis)
        if c:fs.append(c)
        result=Poly(fs)
        assert len(result.vertices)>=4
        assert all(ev(h,p)>=0 for p in result.vertices)
        return result
    def subtract(self,planes):
        """Discard the part covered by all the planes; keep residuals."""
        # A donor with empty intersection does not subdivide anything.
        cand=self
        for h in planes:
            cand=cand.clip(h)
            if cand is None:return [self]
        if all(all(ev(h,p)>=0 for p in self.vertices) for h in planes):return []
        remain=self;out=[]
        for h in planes:
            bad=remain.clip(scale(h,-1))
            if bad is not None:out.append(bad)
            remain=remain.clip(h)
            if remain is None:break
        return out

if __name__=='__main__':
    B=Poly.box([(F(0),F(1))]*3)
    # Two halfspaces cover a box, but neither alone does.
    h=(F(1),F(1),F(1),F(-3,2))
    left=B.subtract([h]);assert len(left)==1
    assert not left[0].subtract([scale(h,-1)])
    # Negative control: gap of width 1/10 remains.
    left=B.subtract([(F(1),F(0),F(0),F(-3,5))]);assert left
    assert left[0].subtract([(F(-1),F(0),F(0),F(1,2))])
    print("exact clipping controls passed")
