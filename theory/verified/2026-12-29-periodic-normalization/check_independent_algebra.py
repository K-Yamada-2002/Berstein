#!/usr/bin/env python3
"""Independent exact finite controls for the cut expansion and trace normalization.

These are algebraic tests, not approximations of the uniform pressure / t theorem.
Use the invariant rational hull [1/4,4/5] and sitewise minimum tests, and
an unrelated cyclic observable counting the two-letter pattern 21.
All computations are Fraction, and cut identities are checked for every layout.
"""
from itertools import product
from functools import lru_cache
from fractions import Fraction as F
from collections import defaultdict
import json

digits = (1,2,3)
L, H = F(1,4), F(4,5)
t = F(41,10)
for d in digits:
    assert L <= 1/(d+H) < 1/(d+L) <= H

@lru_cache(None)
def unary_word(w):
    # Continuant and mobius matrix computed by applying digit map.
    a,b,c,d = 1,0,0,1
    for k in w:
        a,b,c,d = b,a+b*k,d,c+d*k
    return a,b,c,d

@lru_cache(None)
def scale(w):
    return F(1,unary_word(w)[-1]**2)

@lru_cache(None)
def minimum(w):
    a,b,c,d = unary_word(w)
    return min(F(a*x+b,c*x+d) for x in (L,H))

@lru_cache(None)
def allowed(w):
    return all(F(i)+minimum(w[:j][::-1])+minimum(w[j+1:])<=t
               for j,i in enumerate(w))

def flat(ws):
    return tuple(d for w in ws for d in w)

def obs(w):
    return sum(a==2 and b==1 for a,b in zip(w,w[1:]))

@lru_cache(None)
def W(ws):
    w = flat(ws)
    if not allowed(w): return F(0)
    mass = F(1)
    for v in ws: mass *= scale(v)
    return scale(w)/mass * F(3,2)**obs(w)

@lru_cache(None)
def a(w):
    return W((w,))

@lru_cache(None)
def K(u,v):
    if not a(u)*a(v): return F(0)
    return W((u,v)) / (a(u)*a(v))

@lru_cache(None)
def interaction(ws):
    w = flat(ws)
    return (int(allowed(w) or not (allowed(flat(ws[1:])) and
                                   allowed(flat(ws[:-1])))) *
            scale(w)*scale(flat(ws[1:-1])) /
            (scale(flat(ws[:-1]))*scale(flat(ws[1:]))))

def cuts_for(n,circle=False):
    m=n if circle else n-1
    for mask in range(1<<m):
        yield tuple(j for j in range(m) if (mask>>j)&1)

def parts(ws,S,circle=False):
    n=len(ws)
    if not circle:
        edge=(-1,)+S+(n-1,)
        return tuple(ws[edge[i]+1:edge[i+1]+1] for i in range(len(edge)-1))
    assert S
    out=[]
    for i,s in enumerate(S):
        e=S[(i+1)%len(S)]
        length=(e-s)%n or n
        out.append(tuple(ws[(s+1+j)%n] for j in range(length)))
    return tuple(out)

@lru_cache(None)
def open_F(ws,S):
    z=F(1)
    for s in S: z*=K(ws[s],ws[s+1])
    for seg in parts(ws,S): z*=W(seg)
    return z

@lru_cache(None)
def D(ws):
    return sum(((-1)**len(S))*open_F(ws,S)
               for S in cuts_for(len(ws)))

def open_product(ws,S):
    n=len(ws); z=F(1)
    for v in ws: z *= a(v)
    for j in range(n-1): z *= K(ws[j],ws[j+1])
    for i in range(n):
        for j in range(i+3,n+1):
            if all(c not in S for c in range(i,j-1)):
                z *= interaction(ws[i:j])
    return z

def circular_F(ws,S):
    z=F(1); n=len(ws)
    for s in S:z*=K(ws[s],ws[(s+1)%n])
    for seg in parts(ws,S,True): z*=W(seg)
    return z

def circular_product(ws,S):
    n=len(ws); z=F(1)
    for v in ws: z*=a(v)
    for j in range(n): z*=K(ws[j],ws[(j+1)%n])
    for start in range(n):
        for length in range(3,n+1):
            if all((start+j)%n not in S for j in range(length-1)):
                z *= interaction(tuple(ws[(start+j)%n] for j in range(length)))
    return z

def circular_D(ws,S):
    n=len(ws); z=F(1)
    for i in S: z*=K(ws[i],ws[(i+1)%n])
    for seg in parts(ws,S,True): z*=D(seg)
    return z

def words(layout):
    return product(*(tuple(w for w in product(digits,repeat=j) if allowed(w))
                     for j in layout))

def matmul(A,B):
    m=len(A); n=len(B[0]); k=len(B)
    return [[sum(A[i][j]*B[j][l] for j in range(k))
             for l in range(n)] for i in range(m)]
def trace(A):return sum(A[i][i] for i in range(len(A)))
def compositions(k,j):
    if j==1:
        if k>=1:yield (k,)
    else:
        for i in range(1,k-j+2):
            for rest in compositions(k-i,j-1):yield (i,)+rest

states=((1,),(2,),(3,))
dimen=len(states)
KM=[[K(u,v) for v in states] for u in states]
@lru_cache(None)
def open_matrix(k,correction=False):
    if k==1:
        return [[a(u) if u==v else F(0) for v in states] for u in states]
    f=D if correction else W
    return [[sum(f((u,)+z+(v,)) for z in product(states,repeat=k-2))
             for v in states] for u in states]

@lru_cache(None)
def J(u,i,j):
    # Boundaries X,Y not included in the distinguished segment.
    A=[[F(0) for y in states] for x in states]
    for z in product(states,repeat=i+j):
        ws=z[:i]+(u,)+z[i:]
        d=D(ws)
        for X in range(dimen):
            for Y in range(dimen):
                A[X][Y]+=K(states[X],ws[0])*d*K(ws[-1],states[Y])
    return A
def single_dist_formula(u,k):
    val=F(0)
    for i in range(k+1):
        for j in range(k+1-i):
            if i+j<k:val+=trace(matmul(J(u,i,j),open_matrix(k-i-j)))
            else:
                for z in product(states,repeat=k):
                    ws=z[:i]+(u,)+z[i:]
                    val+=D(ws)*K(ws[-1],ws[0])
    return val

def ring_segment_indices(n,S):
    return parts(tuple(range(n)),S,True)
def two_distinct_nonempty(ws,S,k,l):
    # special block marks at 0 and k+1.
    segs=ring_segment_indices(len(ws),S)
    first=next(x for x in segs if 0 in x)
    second=next(x for x in segs if k+1 in x)
    if first==second:return False
    remaining=set(range(len(ws)))-set(first)-set(second)
    return bool(remaining&set(range(1,k+1))) and bool(remaining&set(range(k+2,len(ws))))

def double_dist_formula(u,v,k,l):
    ans=F(0)
    for j in range(k):
        for p in range(k-j):
            for q in range(l):
                for i in range(l-q):
                    A=matmul(J(u,i,j),open_matrix(k-j-p))
                    B=matmul(J(v,p,q),open_matrix(l-q-i))
                    ans+=trace(matmul(A,B))
    return ans

def main():
    out=defaultdict(int)
    for x,y in [(F(1,2),F(47,100)),(F(3,7),F(40,100)),
                (F(4,7),F(55,100)),(F(8,17),F(44,100))]:
        assert x**11 < y**10
        out['branch_weight_inequalities']+=1

    layouts=[(1,)*k for k in range(1,7)] + [(1,2,1),(2,1,2,1),(2,2,2),(1,1,2,1,1)]
    for layout in layouts:
        for ws in words(layout):
            out['words']+=1
            n=len(ws)
            v=F(0)
            for S in cuts_for(n):
                assert open_F(ws,S)==open_product(ws,S)
                out['open_cut_checks']+=1
                part=D(ws) if not S else F(1)
                if S:
                    for c in S:part*=K(ws[c],ws[c+1])
                    for seg in parts(ws,S):part*=D(seg)
                v+=part
            assert W(ws)==v
            out['open_reconstructions']+=1
            if n>=3:
                sgn=F(0); alt=F(0)
                for S in cuts_for(n,True):
                    if S:
                        d=circular_F(ws,S)
                        assert d==circular_product(ws,S)
                        sgn+=(-1)**(1+len(S))*d
                        alt+=circular_D(ws,S)
                        out['circular_cut_checks']+=1
                assert sgn==alt
                out['circular_reconstructions']+=1
                if allowed(flat(ws)) is False and all(K(ws[i],ws[i+1]) for i in range(n-1)):
                    out['nonlocal_failure_words']+=1
    for k in range(2,6):
        direct=sum(sum(circular_D(ws,S) for S in cuts_for(k,True) if S)
                   for ws in product(states,repeat=k))
        via=F(0)
        for j in range(1,k+1):
            for comp in compositions(k,j):
                mats=[matmul(open_matrix(n,True),KM) for n in comp]
                a0=mats[0]
                for m in mats[1:]:a0=matmul(a0,m)
                via+=F(k,j)*trace(a0)
        assert direct==via
        out['cycle_logdet_coefficients']+=1
    for u in [(1,2),(2,1),(2,2),(3,1)]:
        for k in range(1,5):
            direct=sum(sum(circular_D((u,)+z,S) for S in cuts_for(k+1,True) if S)
                       for z in product(states,repeat=k))
            assert direct==single_dist_formula(u,k)
            out['single_distinguished_checks']+=1
    for u,v in [((1,2),(2,1)),((2,2),(1,1)),((3,2),(2,3))]:
        for k,l in [(1,1),(1,2),(2,1),(2,2),(1,3),(3,1)]:
            total=F(0)
            for z in product(states,repeat=k+l):
                ws=(u,)+z[:k]+(v,)+z[k:]
                total+=sum(circular_D(ws,S) for S in cuts_for(k+l+2,True)
                           if S and two_distinct_nonempty(ws,S,k,l))
            assert total==double_dist_formula(u,v,k,l),(u,v,k,l,total,double_dist_formula(u,v,k,l))
            out['double_distinguished_checks']+=1
    print(json.dumps(dict(out),indent=2,sort_keys=True))
if __name__=='__main__':main()
