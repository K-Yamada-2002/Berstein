#!/usr/bin/env python3
"""Exact one-state q,z polygon cover tester (independent of floating explorer).

All arithmetic Fraction. For the fixed mask and strip library, donor exhaustion
is exact. A positive result is local one-step coverage, unless all accepted
parent cells are checked against the same fixed mask. No claim of spectrum gap
from a negative result.
"""
import argparse,json,time
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from collections import Counter
def mat(w):
    a,b,c,d=1,0,0,1
    for t in map(int,w):a,b,c,d=b,a+t*b,d,c+t*d
    return a,b,c,d
def mul(A,B):
    a,b,c,d=A;e,f,g,h=B
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
def tr(M):
    a,b,c,d=M
    return a,c,b,d
def ev(h,p):return h[0]*p[0]+h[1]*p[1]+h[2]
def add(h,g):return tuple(a+b for a,b in zip(h,g))
def scale(h,k):return tuple(a*k for a in h)
def sub(h,g):return add(h,scale(g,-1))
def area(P):return sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(P,P[1:]+P[:1]))/2
def clean(P):
    t=[]
    for p in P:
        if not t or p!=t[-1]:t.append(p)
    if t and t[0]==t[-1]:t.pop()
    return t if len(t)>=3 and area(t)>0 else []
def clip(P,h):
    if not P:return []
    V=[ev(h,p) for p in P]
    if min(V)>=0:return P
    if max(V)<=0:return []
    out=[]
    for a,b,x,y in zip(P,P[1:]+P[:1],V,V[1:]+V[:1]):
        if x>=0:out.append(a)
        if x*y<0:
            t=x/(x-y);p=tuple(a[i]+(b[i]-a[i])*t for i in (0,1))
            assert ev(h,p)==0
            out.append(p)
    return clean(out)
def halfplanes(P):
    return [(a[1]-b[1], b[0]-a[0], a[0]*b[1]-a[1]*b[0]) for a,b in zip(P,P[1:]+P[:1])]
def subtract(P,hs):
    A=P
    for h in hs:
        A=clip(A,h)
        if not A:return [P]
    X=P;out=[]
    for h in hs:
        B=clip(X,scale(h,-1))
        if B:out.append(B)
        X=clip(X,h)
        if not X:break
    return out
def cover(T,donors):
    res=[T];selected=[]
    for key,P in donors:
        hs=halfplanes(P)
        new=[]
        before=sum(area(p) for p in res)
        for R in res:new+=subtract(R,hs)
        after=sum(area(p) for p in new)
        assert before>=after
        if after<before:selected.append(key)
        res=new
        if not res:break
    return res,selected
class Chart:
    def __init__(self,graph,mask):
        txt=Path(graph).read_text().splitlines()
        N,U=map(int,txt[0].split());name,lo,hi,r,s,n=txt[1].split()
        a,b,p,q=[F(int(z),U) for z in (lo,hi,r,s)];self.box=(a,b,p,q)
        assert name=='22_all' and 0<a<b<1 and 0<p<q<1
        self.pl=p*(b-a)/2/(1+p*(a+b)/2);self.ph=q*(b-a)/2/(1+q*(a+b)/2)
        frm=(1,-(a+b)/2,0,(b-a)/2);to=((b-a)/2,(b+a)/2,0,1)
        self.W=[]
        for t in txt[2:2+int(n)]:
            k,w,*M=t.split();M=tuple(map(int,M))
            if k!='0' or w=='~':continue
            assert M==mat(w)
            assert all(a<=F(M[0]*x+M[1],M[2]*x+M[3])<=b for x in (a,b))
            Mt=tr(M)
            assert all(p<=F(Mt[0]*x+Mt[1],Mt[2]*x+Mt[3])<=q for x in (p,q))
            self.W.append((w,mul(mul(frm,M),to),(-1)**len(w)))
        self.W.append(("-", (1,0,0,1), 1))
        with open(mask,'rb') as f:
            A,B,q0,z0=f.readline().decode().split();self.Q,self.Z=int(A),int(B)
            self.q0,self.z0=F(q0),F(z0);self.mask=f.read()
        self.dx=(1-2*self.q0)/self.Q;self.dy=2*self.z0/self.Z
        assert len(self.mask)==4*self.Q*self.Z and set(self.mask)<={0,1}
    def idx(self,s,x,y,t):return (((s*self.Q+x)*self.Z+y)*2+t)
    def tri(self,x,y,t):
        x,y=F(x),F(y)
        return [(x,y),(x+1,y),(x+1,y+1)] if t==0 else [(x,y),(x+1,y+1),(x,y+1)]
    def H(self,r,t,x,y,s):
        e=(-1)**s;q=self.q0+self.dx*x;z=-self.z0+self.dy*y
        assert 1-e*r*t>0
        a=(t*(1-q)+r*e*q-r*t*z)/(1-e*r*t)
        return a,1-q,e*q,z-e*a
    def exact_initial(self):
        good=[]
        for s,x,y,t in product(range(2),range(self.Q),range(self.Z),range(2)):
            ok=all(abs(A)<min(B,abs(C)) for r,u,(v,w) in product((self.pl,self.ph),(self.pl,self.ph),self.tri(x,y,t))
            for A,B,C,D in [self.H(r,u,v,w,s)])
            good.append(int(ok))
        return bytes(good)
    def runs(self,s,x):
        out=[];lo=None
        for t in range(2*self.Z+1):
            v=t<2*self.Z and self.mask[self.idx(s,x,t//2,t%2)]
            if v and lo is None:lo=t
            if not v and lo is not None:
                a,b=lo//2,t//2;u,v=lo%2,t%2
                out.append((x,x+1,u,a-u*x,v,b-v*x));lo=None
        return out
    def strip_library(self,s,slope=True,span=None):
        Q,Z=self.Q,self.Z
        R=[self.runs(s,x) for x in range(Q)]
        out=[B for run in R for B in run] if slope else []
        if span is None:span=Q
        # All maximum common vertical runs for each starting slab, span and fixed slope.
        for p in (-2,-1,0,1,2) if slope else (0,):
            for q in range(Q):
                C=None
                for x in range(q,min(Q,q+span)):
                    fresh=[]
                    for _,_,sl,l,sh,h in R[x]:
                        a=max((sl-p)*x+l,(sl-p)*(x+1)+l)
                        b=min((sh-p)*x+h,(sh-p)*(x+1)+h)
                        if a<b:fresh.append((a,b))
                    C=fresh if C is None else [(max(a,l),min(b,h)) for a,b in fresh for l,h in C if max(a,l)<min(b,h)]
                    if not C:break
                    out.extend((q,x+1,p,a,p,b) for a,b in C)
        out=list(set(out));out.sort(key=lambda B:(((B[1]-B[0])*((B[4]-B[2])*F(B[0]+B[1],2)+B[5]-B[3])),B),reverse=True)
        for q0,q1,sl,l,sh,h in out:
            assert 0<=q0<q1<=Q
            for x in range(q0,q1):
                assert any(all(rl*v+al<=sl*v+l<=sh*v+h<=rh*v+ah for v in (x,x+1)) for _,_,rl,al,rh,ah in R[x])
        return out
    def map(self,r,t,s,i,j):
        a,L,e=self.W[i];b,R,f=self.W[j];eps=(-1)**s*e*f
        def at(x,y):
            A,B,C,D=mul(mul(tr(L),self.H(r,t,x,y,s)),R)
            den=e*(B+eps*C)
            return den,(e*eps*C-self.q0*den)/self.dx,(e*(D+eps*A)+self.z0*den)/self.dy
        u=at(0,0);v=at(1,0);w=at(0,1)
        return int(eps<0),tuple((v[k]-u[k],w[k]-u[k],u[k]) for k in range(3))
    def pre(self,P,B,maps):
        x0,x1,sl,l,sh,h=B
        for D,X,Y in maps:
            for a in (D,sub(X,scale(D,x0)),sub(scale(D,x1),X),
                       sub(sub(Y,scale(X,sl)),scale(D,l)),
                       sub(add(scale(X,sh),scale(D,h)),Y)):
                P=clip(P,a)
                if not P:return []
        return P
    def prove(self,root,slopes=True,span=None,PS=1,early=True):
        s,x,y,t=root;T=self.tri(x,y,t)
        assert self.mask[self.idx(s,x,y,t)]
        libs=[self.strip_library(s,slopes,span) for s in range(2)]
        last=[];allpass=True
        for pi,ti in product(range(PS),repeat=2):
            d=(self.ph-self.pl)/PS
            r0,r1=self.pl+d*pi,self.pl+d*(pi+1)
            t0,t1=self.pl+d*ti,self.pl+d*(ti+1)
            rem=[T];donors=[];num=0;striptests=0
            for i,j in product(range(len(self.W)),repeat=2):
                if i==j==len(self.W)-1:continue
                ss=-1;maps=[]
                for r,t0_ in product((r0,r1),(t0,t1)):
                    ss,m=self.map(r,t0_,s,i,j);maps.append(m)
                P=self.pre(T,(0,self.Q,0,0,0,self.Z),maps)
                if not P:continue
                D,X,Y=maps[0]
                V=[]
                for a in P:
                    k=ev(D,a)
                    if k==0:V=None;break
                    assert k>0
                    V.append((ev(X,a)/k,ev(Y,a)/k))
                x0,x1,y0,y1=(0,self.Q,0,self.Z) if V is None else (min(x for x,y in V),max(x for x,y in V),min(y for x,y in V),max(y for x,y in V))
                for B in libs[ss]:
                    a,b,c,d,e,f=B
                    if b<x0 or a>x1 or max(e*a+f,e*b+f)<y0 or min(c*a+d,c*b+d)>y1:continue
                    striptests+=1
                    C=self.pre(P,B,maps)
                    if not C:continue
                    num+=1
                    key=(self.W[i][0],self.W[j][0],ss,*B)
                    donors.append((key,C))
            # Largest polygon first; exact poly cover. Exhaustion includes every donor from library.
            donors.sort(key=lambda item:area(item[1]),reverse=True)
            rem,chosen=cover(T,donors)
            result={'shape_split':[pi,ti],'library_sizes':list(map(len,libs)),
                  'striptests':striptests,'nondegenerate_donors':num,'covered':not rem,
                  'remaining_area':str(sum(area(p) for p in rem)),'selected':chosen}
            if rem:
                R=rem[0]
                witness=tuple(sum(p[d] for p in R)/len(R) for d in (0,1))
                # verify witness fails every donor halfplane test exactly, if centroid in residual interior
                assert all(any(ev(h,witness)<0 for h in halfplanes(P)) for _,P in donors)
                result['witness_grid']=[str(v) for v in witness]
                result['witness_qz']=[str(self.q0+self.dx*witness[0]),str(-self.z0+self.dy*witness[1])]
                allpass=False
            last.append(result)
            if early and not allpass:break
        return {'root':list(root),'sloped_library':slopes,'span':span or self.Q,
                'shape_subdivision':PS,'covered':allpass,'parts':last}
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('graph');p.add_argument('mask')
    p.add_argument('--root',nargs=4,type=int)
    p.add_argument('--rect-only',action='store_true')
    p.add_argument('--span',type=int)
    p.add_argument('--ps',type=int,default=1)
    p.add_argument('--audit-initial',action='store_true')
    args=p.parse_args();C=Chart(args.graph,args.mask)
    if args.audit_initial:
        E=C.exact_initial();assert E==C.mask, (sum(E),sum(C.mask))
        print(json.dumps({'monotone_initial':sum(E),'matches_frozen':True}))
    if args.root:
        print(json.dumps(C.prove(tuple(args.root),not args.rect_only,args.span,args.ps),indent=2))
