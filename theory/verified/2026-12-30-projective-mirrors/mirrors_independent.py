# Independent symbolic matrix replay, uses SymPy 1.14.
import sympy as s
import json
from itertools import product
D=2805; q=s.sqrt(D)
B='3133'; pairs=(('321333','331233',1),('32121333','33121233',16),('33312333','33213333',1))
def norm(x):return s.radsimp(s.cancel(x))
def mat(w):
    X=s.eye(2)
    for z in w:X=s.Matrix(X)*s.Matrix([[0,1],[1,int(z)]])
    return X
def period(w):
    a,b,c,d=list(mat(w));return norm((a-d+q)/(2*c))
m,M,r=map(period,(B,'1333',B[::-1]))
Z=s.Matrix([[norm((1+r*M)/(M-m)),norm(-m*(1+r*M)/(M-m))],[r,1]])
def conj(w):
    Q=Z*mat(w)*Z.inv()
    Q=Q.applyfunc(norm)
    Q=(Q/Q[1,1]).applyfunc(norm)
    return Q
T=conj(B)
tau=norm((2807-53*q)/2)
assert (T-s.diag(tau,1)).applyfunc(norm)==s.zeros(2)
out=[]
for u,v,e in pairs:
    F,G=map(conj,(u,v))
    a,g=F[0,1],F[1,0];b,d=G[0,1],G[1,0]
    lam=norm(F.det())
    assert norm(G.det()-lam)==0 and norm(a*g-b*d)==0 and norm((g-d)*(a-b)-e*lam)==0
    assert s.Rational(7,100)<a<b<s.Rational(1,10)
    assert -s.Rational(1,100)<g<d<0
    assert s.Rational(1,10**8)<lam<s.Rational(1,10**5)
    assert s.Rational(16,100)<a+b<s.Rational(17,100)
    assert b-a>s.Rational(1,1000)
    assert -s.Rational(1,100)<lam+a*g<0
    # Bilinear covariance and E(a,b) checked as symbolic coefficients,
    # not sampled t-values. Substitute abstract variables, then field-reduce.
    t,x,y=s.symbols('t x y')
    A=1-(lam+a*g)*t; V=(g+d)*t; rho=lam*t; H=a+b
    X=1+g*t*x;Y=1+d*t*y
    U=a*X+rho*x;W=b*Y+rho*y
    E=lambda x,y:A*(x+y)+V*x*y-H
    residual=s.Poly(s.expand(A*(U*Y+W*X)+V*U*W-H*X*Y-rho*E(x,y)),t,x,y)
    assert all(norm(c)==0 for c in residual.coeffs())
    assert all(norm(c)==0 for c in s.Poly(s.expand(E(a,b)+rho*H),t).coeffs())
    # Exact raw trace/involution formula from integer matrices.
    U0,V0=mat(u),mat(v); G0=mat(B)
    tr=[int(s.trace(U0*G0**k)) for k in (0,1)]
    assert tr==[int(s.trace(V0*G0**k)) for k in (0,1)]
    assert s.trace(G0)==53 and s.trace(U0*V0.inv())==2+e
    for k in (0,1,2,6):
        X=U0*G0**k;Y=V0*G0**k;T=s.trace(X)
        J=X+Y-T*s.eye(2)
        assert s.trace(Y)==T and J*J==(T*T-4-e)*s.eye(2) and J*X==Y*J
        assert (T-1)**2<T*T-4-e<T*T
    out.append({'words':[u,v],'e':e,'traces':tr,'a':str(a),'b':str(b),'lambda':str(lam),'g':str(g),'d':str(d)})
print(json.dumps(out,indent=2))
