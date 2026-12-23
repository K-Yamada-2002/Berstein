"""Exact closed-cover verifier for affine projective boxes.

Each legal move acts linearly on the homogeneous bilinear form. Child-box
preimages are rational halfspace intersections. This verifier subtracts
these polytopes exactly from a parent box. It does not call the search
implementation or use floating-point bounds.

A fixed table consisting solely of accepted boxes, once every box passes,
proves an invariant set of equations. A successful individual box or
finite pass does not.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from collections import defaultdict
from functools import lru_cache
import sys,json,time
from poly import Poly,ev,add,scale,subtract

def matmul(A,B):
    a,b,c,d=A;e,f,g,h=B
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def transpose(A):
    a,b,c,d=A;return a,c,b,d
def trans(L,H,R):return matmul(matmul(transpose(L),H),R)

class Graph:
    def __init__(self,path,phys=False):
        lines=Path(path).read_text().splitlines()
        self.N,U,self.split,self.hi,self.hj=map(int,lines[0].split())
        assert self.N>0 and U>0 and 0<=self.split<self.N
        assert 0<=self.hi<self.N and 0<=self.hj<self.N
        if self.split:assert (self.hi<self.split)!=(self.hj<self.split)
        self.rows=[];self.hl=[];self.parts=[]
        for line in lines[1:]:
            z=line.split();self.rows.append(tuple(map(int,z[:3])))
            lo,hi=F(int(z[3]),U),F(int(z[4]),U)
            self.hl.append((lo,hi))
            self.parts.append(tuple(int(v) for v in z[6:8]) if len(z)>=8 else (-1,-1))
        assert len(self.rows)==self.N
        for i,row in enumerate(self.rows):
            lo,hi=self.hl[i]
            assert 0<=lo<hi<=1 and any(t>=0 for t in row)
            for d,j in enumerate(row,1):
                assert -1<=j<self.N
                if j>=0:
                    if self.split: assert (i<self.split)==(j<self.split)
                    a,b=self.hl[j]
                    assert lo<=F(1)/(d+b)<F(1)/(d+a)<=hi
            for j in self.parts[i]:
                assert -1<=j<self.N
                if j>=0:
                    if self.split: assert (i<self.split)==(j<self.split)
                    a,b=self.hl[j]
                    assert lo<=a<b<=hi
                    assert self.parts[j]==(-1,-1)
                    assert all(u<0 or u==v for u,v in zip(self.rows[j],row))
    @lru_cache(None)
    def axis(self,i,depth):
        def prefix(n,j,M):
            l,h=self.hl[i];a,b=self.hl[j]
            mid,rad=(l+h)/2,(h-l)/2
            mid2,rad2=(a+b)/2,(b-a)/2
            Z=matmul(matmul((1,-mid,0,rad),M),(rad2,mid2,0,1))
            yield (n,j,Z,False)
            for k in self.parts[j]:
                if k>=0:
                    a,b=self.hl[k];mid2,rad2=(a+b)/2,(b-a)/2
                    Z=matmul(matmul((1,-mid,0,rad),M),(rad2,mid2,0,1))
                    yield (n,k,Z,True)
            if n<depth:
                for d,c in enumerate(self.rows[j],1):
                    if c>=0:yield from prefix(n+1,c,matmul(M,(0,1,1,d)))
        return tuple(prefix(0,i,(1,0,0,1)))
    @lru_cache(None)
    def moves(self,i,j,depth,sign):
        # basis matrices for affine coordinates (a,q,z,constant).
        s=-1 if sign else 1
        basis=((1,0,0,-s),(0,-1,s,0),(0,0,0,1),(0,1,0,0))
        out=[]
        for n,k,L,p in self.axis(i,depth):
            for m,l,R,q in self.axis(j,depth):
                if (n+m>0 or p or q) and n+m<=depth:
                    M=tuple(zip(*(trans(L,H,R) for H in basis)))
                    out.append((n+m,k,l,M))
        return tuple(sorted(out,key=lambda x:x[0]))

class Table:
    def __init__(self,path,graph):
        with open(path,'rb') as f:
            N,K,Q,Z,split,depth,q0,k0,z0=f.readline().decode().split()
            self.N,self.K,self.Q,self.Z,self.split,self.depth=map(int,(N,K,Q,Z,split,depth))
            self.q0,self.k0,self.z0=map(F,(q0,k0,z0))
            self.data=bytearray(f.read())
        assert self.N==graph.N and self.split==graph.split
        assert self.K>0 and self.Q>0 and self.Z>0 and self.depth>0
        assert 0<self.q0<F(1,2) and self.k0>0 and 0<self.z0<1
        assert len(self.data)==2*self.N*self.N*self.K*self.Q*self.Z
        assert set(self.data)<={0,1}
    def idx(self,i,j,s,a,q,z):
        assert 0<=i<self.N and 0<=j<self.N and s in (0,1)
        assert 0<=a<self.K and 0<=q<self.Q and 0<=z<self.Z
        if self.split:assert (i<self.split)!=(j<self.split)
        return (((((i*self.N+j)*2+s)*self.K+a)*self.Q+q)*self.Z+z)
    @lru_cache(None)
    def cuts(self):
        return (tuple(-self.k0+2*self.k0*k/self.K for k in range(self.K+1)),
                tuple(self.q0+(1-2*self.q0)*q/self.Q for q in range(self.Q+1)),
                tuple(-self.z0+2*self.z0*z/self.Z for z in range(self.Z+1)))
    def bounds(self,a,q,z):
        return tuple((cs[i],cs[i+1]) for cs,i in zip(self.cuts(),(a,q,z)))
    def alive_runs(self,i,j,s,a,q,lo,hi):
        p=lo
        while p<hi:
            while p<hi and not self.data[self.idx(i,j,s,a,q,p)]:p+=1
            t=p
            while p<hi and self.data[self.idx(i,j,s,a,q,p)]:p+=1
            if p>t:yield t,p
    def keys(self):
        N,K,Q,Z=self.N,self.K,self.Q,self.Z
        for i,j,s,a,q,z in product(range(N),range(N),range(2),range(K),range(Q),range(Z)):
            if self.split and (i<self.split)==(j<self.split):continue
            if self.data[self.idx(i,j,s,a,q,z)]:yield i,j,s,a,q,z

def planes_for(L,coords,bounds):
    # Linear homogeneous numerator for each affine projective coordinate.
    out=[L]
    for n,(a,b) in zip(coords,bounds):
        out.extend((subtract(n,scale(L,a)),subtract(scale(L,b),n)))
    return out
def intersections(cuts,lo,hi):
    return [i for i in range(len(cuts)-1) if cuts[i]<hi and cuts[i+1]>lo or lo==hi and cuts[i]<=lo<=cuts[i+1]]

def prove(G,T,key,limit=10000,collect=None,witness=None):
    i,j,s,a,q,z=key
    bounds=T.bounds(a,q,z)
    cuts=T.cuts()
    if not (max(map(abs,bounds[0])) < min(bounds[1][0],1-bounds[1][1]) and max(map(abs,bounds[2]))<1):
        raise ValueError("parent not in monotone crossing domain")
    initial=Poly.box(bounds);missing=[initial];tested=0
    def use(planes,child_keys,L,coords):
        nonlocal missing
        updated=[];used=[]
        for u in missing:
            P=u
            for h in planes:
                P=P.clip(h)
                if P is None:break
            if P is not None:used.append(P)
            updated.extend(u.subtract(planes))
        if used and collect is not None:
            for key2 in child_keys:
                p2=planes_for(L,coords,T.bounds(*key2[3:]))
                for region in used:
                    P=region
                    for h in p2:
                        P=P.clip(h)
                        if P is None:break
                    if P is not None:
                        collect.add(key2);break
        missing=updated
    for n,l,r,H in G.moves(i,j,T.depth,s):
        # Fixed move, choose the sign of B and C after normalization.
        A,B,C,D=H
        for e,s2 in product((1,-1),(0,1)):
            sign=-1 if s2 else 1
            L=scale(add(B,scale(C,sign)),e)
            coords=(scale(A,e),scale(C,e*sign),scale(add(D,scale(A,sign)),e))
            dom=planes_for(L,coords,tuple((cs[0],cs[-1]) for cs in cuts))
            for z0 in list(missing):
                # Restrict the current residual to this move's entire domain.
                P=z0
                for h in dom:
                    P=P.clip(h)
                    if P is None:break
                if P is None:continue
                # Denominator cannot vanish within normalized domain: if L=0,
                # all three constrained numerators vanish, so all coefficients
                # of H' vanish, impossible for invertible digit maps and B+|C|=1.
                assert all(ev(L,p)>0 for p in P.vertices)
                ranges=[]
                for h in coords:
                    vals=[ev(h,p)/ev(L,p) for p in P.vertices]
                    ranges.append((min(vals),max(vals)))
                aa,qq,zz=(intersections(cs,*v) for cs,v in zip(cuts,ranges))
                if not aa or not qq or not zz:continue
                # The entire preimage may be a single bounding rectangle of
                # accepted child cells; test that before finer subtraction.
                if all(T.data[T.idx(l,r,s2,A0,Q0,Z0)] for A0,Q0,Z0 in product(aa,qq,zz)):
                    child=tuple((cs[v[0]],cs[v[-1]+1]) for cs,v in zip(cuts,(aa,qq,zz)))
                    planes=planes_for(L,coords,child)
                    use(planes,((l,r,s2,a0,q0,z0) for a0,q0,z0 in product(aa,qq,zz)),L,coords)
                else:
                    for A0,Q0 in product(aa,qq):
                        for lo,hi in T.alive_runs(l,r,s2,A0,Q0,zz[0],zz[-1]+1):
                            child=((cuts[0][A0],cuts[0][A0+1]),(cuts[1][Q0],cuts[1][Q0+1]),(cuts[2][lo],cuts[2][hi]))
                            planes=planes_for(L,coords,child)
                            use(planes,((l,r,s2,A0,Q0,z0) for z0 in range(lo,hi)),L,coords)
                            tested+=1
                            if not missing:return True,tested,0
                            if tested>limit or len(missing)>limit:return False,tested,len(missing)
                if not missing:return True,tested,0
    if missing and witness is not None:
        P=missing[0]
        point=tuple(sum(v[i] for v in P.vertices)/len(P.vertices) for i in range(3))
        # Independent of the polyhedral subtraction: map the exact point under
        # every move, including both incident grid cells on a boundary.
        def audit(point):
            inside=0;donors=0
            for n,l,r,H in G.moves(i,j,T.depth,s):
                A,B,C,D=(ev(h,point) for h in H)
                if B==0 or C==0:continue
                if B<0:A,B,C,D=-A,-B,-C,-D
                sign=1 if C>0 else -1;sg=0 if C>0 else 1
                L=B+abs(C)
                vals=(A/L,abs(C)/L,(D+sign*A)/L)
                groups=[tuple(k for k in range(len(cs)-1) if cs[k]<=v<=cs[k+1]) for cs,v in zip(cuts,vals)]
                if all(groups):
                    inside+=1
                    if any(T.data[T.idx(l,r,sg,a0,q0,z0)] for a0,q0,z0 in product(*groups)):
                        donors+=1
            return inside,donors
        # Prefer a compact rational witness, verified directly after rounding.
        for d in (10**6,10**8,10**10,10**12,10**16,10**24):
            rounded=tuple(F(round(t*d),d) for t in point)
            if all(a<=v<=b for v,(a,b) in zip(rounded,bounds)):
                inside,donors=audit(rounded)
                if donors==0:point=rounded;break
        else:inside,donors=audit(point)
        assert donors==0, "uncovered point was actually served"
        witness.update({'point':list(map(str,point)),'within_grid_moves':inside,'serving_moves':donors,'depth':T.depth})
    return False,tested,len(missing)

if __name__=='__main__':
    G=Graph(sys.argv[1]);T=Table(sys.argv[2],G)
    n=int(sys.argv[3]) if len(sys.argv)>3 else 10
    keys=list(T.keys())
    if len(sys.argv)>4:
        keys=[tuple(map(int,k.split(':'))) for k in sys.argv[4:]]
    else:
        keys=[keys[k*len(keys)//n] for k in range(n)] if keys else []
    a=time.monotonic()
    for key in keys:
        assert T.data[T.idx(*key)]
        w={};res=prove(G,T,key,witness=w)
        print(key,res,round(time.monotonic()-a,3),flush=True)
        if w:print("WITNESS",json.dumps(w),flush=True)
