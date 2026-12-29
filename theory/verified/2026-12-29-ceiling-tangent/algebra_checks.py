#!/usr/bin/env python3
"""Exact supplementary checks for the fixed-ceiling and tangent proof.

Not a numerical validation of the analytic estimates. Only Python stdlib;
finite tests of algebraic identities, relevant numerical room, and rotation
counting. The general proofs are in fixed-ceiling.md and tangent.md.
"""
from fractions import Fraction as F
from itertools import product
import json

Id = (1, 0, 0, 1)

def times(M, N):
    a,b,c,d = M; e,f,g,h=N
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)

def det(M):
    a,b,c,d=M
    return a*d-b*c

def matrix(w):
    m=Id
    for a in w:
        m=times(m,(0,1,1,a))
    return m

def trans(m):
    a,b,c,d=m
    return (a,c,b,d)

def inverse(m):
    a,b,c,d=m
    e=det(m)
    assert abs(e)==1
    return (d*e,-b*e,-c*e,a*e)

def f(m,x):
    a,b,c,d=m
    return (a*x+b)/(c*x+d)

def deriv(m,x):
    return F(abs(det(m)),1)/(m[2]*x+m[3])**2

def rho(m):
    return F(m[2],m[3])

def ell(m):
    return F(1,m[3]**2)

def qtest(a,b):
    assert a**11 < b**10

# Rational inequality room in the uniform word proof.
for a,b in [(F(1,2),F(47,100)),(F(3,7),F(40,100)),
            (F(4,7),F(55,100)),(F(8,17),F(44,100))]:
    qtest(a,b)
D=F(11,20)
assert F(1,2)-F(41,40)*(1-D)==F(31,800)>F(1,40)
assert F(64,40)>1
for c in range(1,33):
    beta=F(1,10000*c)
    eta=beta/(128*c)
    assert D*beta/(16*c)>eta and beta*(D-F(1,2))/3>eta
    assert F(1,500*c)>2*beta*F(41,40)

# Exact algebra for arbitrary finite ternary words; the actual equality graph
# is a subset, so the identities aren't tested only on curated roots.
words=[w for n in range(4) for w in product(range(1,4),repeat=n)]
points=[F(0),F(2,7),F(3,5),F(1)]
pair_cases=arm_cases=prod_cases=trace_cases=0
mutation_rejected={"wrong_central_sign":0,"wrong_Gamma_10":0,"wrong_reversal":0}
for U in words:
    M=matrix(U)
    p=rho(M)
    if U:
        assert p==F(matrix(U[:-1])[3],M[3])
    for V in words:
        N=matrix(V)
        assert ell(times(M,N))==ell(M)*ell(N)/(1+rho(M)*f(N,F(0)))**2
        prod_cases+=1
        a,b,c,d=M
        # Exact normalized rank-one decomposition: only the upper-left entry differs.
        assert F(a,d)-F(b,d)*F(c,d)==det(M)*ell(M)
        trace_cases+=1
        for numerator in (11,13):
            Dmat=(-10,numerator,0,10)
            Tinv=times(times(inverse(M),Dmat),N)
            assert abs(det(Tinv))==100 and times(M,Tinv)==times(Dmat,N)
            a,b,c,d=Tinv
            for x,z in product(points,repeat=2):
                den=(1+p*x)*(p*(a*z+b)+c*z+d)
                assert den != 0
                Gamma=abs(den)/10
                Psi=(x*(c*z+d)-a*z-b)/den
                assert Gamma== (1+p*x)*F(N[3],M[3])*(1+rho(N)*z)
                assert deriv(M,x)*deriv(N,z)==ell(M)**2/Gamma**2
                got=f(M,x)+f(N,z)-F(numerator,10)
                assert got==det(M)*ell(M)*Psi
                pair_cases+=1
                mutation_rejected["wrong_central_sign"]+=int(got != -det(M)*ell(M)*Psi)
                # A factor-10 denominator error is always rejected since Gamma>0.
                mutation_rejected["wrong_Gamma_10"]+=int(Gamma != abs(den))
        # The scalar trace factor of a marked block.
        for i in (1,2,3,4):
            K=times(times(trans(M),(0,1,1,i)),N)
            a,b,c,d=K
            for x,z in product(points,repeat=2):
                direct=x*(a*z+b)+c*z+d
                want=M[3]*N[3]*(1+rho(M)*x)*(1+rho(N)*z)*(i+f(M,x)+f(N,z))
                assert direct==want,(U,V,M,N,i,x,z,direct,want,K)
                B=times(times(M,(0,1,1,i)),N)
                a1,b1,c1,d1=B
                wrong=x*(a1*z+b1)+c1*z+d1
                mutation_rejected["wrong_reversal"]+=int(wrong!=want)
                arm_cases+=1
assert all(count>0 for count in mutation_rejected.values())

# Nonadjacent and adjacent high sites: the cross maps have the asserted
# contraction uniformly in the inside word and both center digits.
cross_cases=0
for n in range(5):
    for V in product(range(1,5),repeat=n):
        for i,k in product((3,4),repeat=2):
            for M in (matrix(V+(k,)),matrix(tuple(reversed(V))+(i,))):
                assert M[3]>=3
                for x,z in product(points,repeat=2):
                    assert abs(f(M,x)-f(M,z)) <= abs(x-z)/9
                    cross_cases+=1

# A rational piecewise linear monotone cutoff suffices for checking the
# exact telescope; the general proof uses smooth monotone theta.
def theta(x):
    return min(F(1),max(F(0),x-1))
telescope_cases=0
for U in product(range(1,4),repeat=7):
    r=2*ell(matrix(U))
    assert r<F(1,2)
    total=F(0)
    for j in range(1,len(U)+1):
        M=matrix(U[:j])
        h=ell(M)/r
        weight=theta(h/rho(M)**2)-theta(h)
        assert weight==theta(ell(matrix(U[:j-1]))/r)-theta(h)
        assert weight>=0
        if weight:
            assert F(1,16)<=h<=2
        total+=weight
        telescope_cases+=1
    assert total==1

# Abstract rotation average: the mask of positions in the window is the
# only information used by the count. The inequality holds for every n
# by the argument in the text; this is a finite control.
mask_cases=0
for n in range(1,13):
    for bits in product((0,1),repeat=n):
        m=sum(bits)
        single=F(m,n)
        maximum=F(int(m>0),n)
        pair_total=sum(sum(bits[j] and bits[(j+k)%n] for k in range(1,n))
                       for j in range(n))
        pair_average=F(pair_total,n)
        assert 0<=single-maximum<=pair_average
        if m<=1:
            assert single==maximum
        else:
            assert single<=pair_average
        mask_cases+=1
print(json.dumps(dict(pair_formula_cases=pair_cases,arm_weight_cases=arm_cases,
    matrix_product_cases=prod_cases,rank_one_cases=trace_cases,
    cross_contraction_cases=cross_cases,telescope_steps=telescope_cases,
    rotation_masks=mask_cases,mutation_rejected=mutation_rejected,
    exponent_integer_checks="all pass"),indent=2))
