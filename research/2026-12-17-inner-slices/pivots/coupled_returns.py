"""Check exact paired-return conjugacies and the unsynchronised control."""
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from bottlenecks import mm, context, opts

D=Path(__file__).resolve().parent
P=json.loads((D/'periodic.json').read_text())
I=(1,0,0,1)
ONE=mm('1')

def mul(A,B):
    a,b,c,d=A;e,f,g,h=B
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h

def det(A):
    a,b,c,d=A
    return a*d-b*c

def tr(A):
    return A[0]+A[3]

def transpose(A):
    a,b,c,d=A
    return a,c,b,d

def cross(A,B):
    a,b,c=A;x,y,z=B
    return b*z-c*y,c*x-a*z,a*y-b*x

def adj(A):
    a,b,c,d=A
    return d,-b,-c,a

def add(A,B):return tuple(a+b for a,b in zip(A,B))

def neg(A):return tuple(-a for a in A)

def check_all_n(name,rows,X,Y):
    # F1^n = U I + V F1. Verify all coefficients of
    # (U X+V Y)*A*(U I+V F1) - B*(U I+V F1)*(U X+V Y).
    for row in rows:
        A,B=matpair(row,0)
        C,E=matpair(row,1)
        assert mul(X,A)==mul(B,X)
        assert mul(Y,C)==mul(E,Y)
        assert add(mul(X,C),mul(Y,A))==add(mul(B,Y),mul(E,X))
    d=(det(X),det(add(X,Y))-det(X)-det(Y),det(Y))
    if name=='C21':
        assert all(x>0 for x in d)
    else:
        assert d==(-1,-1,1)
        # determinant is minus det(U I+V F1) = -(-1)^n.
    return d

def reverse_matrix(w):
    a,b,c,d=1,0,0,1
    for digit in reversed(w):
        x=int(digit)
        a,b,c,d=c,d,a+x*c,b+x*d
    return a,b,c,d

def matpair(row,n):
    a,b=row['stop']
    assert a[0]+b[0] in ('21','12')
    a,b=a+'1'*n,b+'1'*n
    assert context(a)==context(b)=='111'
    assert det(mm(a))==det(mm(b))
    return mm(a),mm(b)

def conjugator(M,N):
    a,b,c,d=M
    e,f,g,h=N
    x,y,z=cross((b,d-a,-c),(f,h-e,-g))
    S=x,y,y,z
    assert det(S)!=0
    assert mul(transpose(M),S)==mul(S,M)
    assert mul(transpose(N),S)==mul(S,N)
    return S

def root(x):
    s=10**32
    a=isqrt(x*s*s)
    return F(a,s),F(a+1,s)

def eigen_ratio(l,r):
    tl,tr0=tr(l),tr(r);delta=det(l)
    assert delta==det(r) and delta in (-1,1)
    a,b=root(tl**2-4*delta);c,d=root(tr0**2-4*delta)
    v=((tl+a)/(tr0+d))**2,((tl+b)/(tr0+c))**2
    return [str(v[0]*10**22//1),str(-(-v[1]*10**22//1))]

def exact_padding_proof(rows):
    # Trace difference for independent i,j padding is bilinear in
    # (U_i,V_i),(U_j,V_j), where ONE^i=U_i I+V_i ONE.
    # The resulting form U_i V_j - V_i U_j vanishes exactly at i=j:
    # det(ONE)=−1, and the off-diagonal of ONE^(j-i) is then zero.
    out=[]
    for i,j in ((0,0),(0,1),(1,0),(1,1)):
        A,B=matpair(rows[0],i)
        C,E=matpair(rows[1],j)
        out.append(tr(mul(A,C))-tr(mul(B,E)))
    assert out==[0,1,-1,0]
    return out

def main():
    results={}
    for name,rows in [('C21',P['C21'][1:]),('C12',P['C12'])]:
        eq=exact_padding_proof(rows)
        certs=[]; zs=[]
        for n in (0,1,2,5,10):
            A,B=matpair(rows[0],n)
            C,E=matpair(rows[1],n)
            T=mm('1'*(8+n))
            assert mul(T,B)==mul(transpose(A),T)
            assert mul(T,E)==mul(transpose(C),T)
            S=conjugator(A,C); Z=mul(adj(T),S)
            assert mul(Z,A)==mul(B,Z) and mul(Z,C)==mul(E,Z)
            certs.append(dict(padding=n,conjugator=Z,cross_det=det(S)))
            zs.append(Z)
        poly=check_all_n(name,rows,zs[0],neg(zs[1]))
        a,b=rows[0]['stop'];c,d=rows[1]['stop']
        for i in range(17):
            for j in range(17):
                l=reverse_matrix(a+'1'*i+c+'1'*j)
                r=reverse_matrix(b+'1'*i+d+'1'*j)
                assert (tr(l)==tr(r)) == (i==j)
        A,B=matpair(rows[0],0)
        C,E=matpair(rows[1],1)
        L,R=mul(A,C),mul(B,E)
        assert tr(L)==tr(R)+1
        for row in rows:
            for w in row['stop']:
                _,_,c,d=mm(w)
                assert c>0 and d>=100
        results[name]=dict(trace_form=eq,conjugator_det_form=poly,synchronous=certs,
                           asynchronous=[tr(L),tr(R),det(L)],
                           multiplier_ratio_scale_22=eigen_ratio(L,R))
    # Discount in 2 padding steps: D_{n+2}>=2D_n. For s=1/3,
    # 100^(-2/3)<.047 and 2^(-2/3)<.631, by cubing.
    assert F('.047')**3 * 100**2>1
    assert F('.631')**3 * 2**2>1
    assert 4*F('.047')/(1-F('.631'))<F('.51')
    # A fixed simultaneous conjugacy puts the diagonal choices on a
    # Lipschitz graph over K3, independently of how many words are allowed.
    # The full ternary continued-fraction set is Lebesgue null: all n-level
    # cylinders have total length at most |I|*rho^n.
    rho=sum((F(1)/(d+F(1,4)))**2 for d in (1,2,3))
    assert rho < 1
    results['ternary_total_length_factor']=str(rho)
    print(json.dumps(results,indent=2))

if __name__=='__main__': main()
