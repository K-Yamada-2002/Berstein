"""Check finite examples at every old 3 directly from both sides."""
from math import isqrt
from constants import matrix

Q=10**245
K=(Q//4,4*Q//5)
def arm(w,interval=K):
    a,b=interval
    for k in reversed(w):
        d=int(k)*Q
        a,b=Q**2//(d+b),(Q**2-1)//(d+a)+1
    return a,b

def period(w):
    return arm(w*(620//len(w)+1))

def peaks(w,l,r):
    for i,c in enumerate(w):
        if c=='3':
            p=arm(w[:i][::-1],l)
            q=arm(w[i+1:],r)
            yield tuple(3*Q+a+b for a,b in zip(p,q))

def display(x,n=56):
    a,b=(s//10**(245-n) for s in x)
    assert a==b
    return str(a//10**n)+"."+str(a%10**n).zfill(n)

def maximum(data):
    j=max(range(len(data)),key=data.__getitem__)
    assert all(i==j or h[1]<data[j][0] for i,h in enumerate(data))
    return j,data[j]

def mul(a,b):
    return a*b//Q

def div(a,b):
    return a*Q//b

def parameter(w):
    a,_,_,d=matrix(w)
    t=a+d
    return (t*Q+isqrt((t*t-4*(-1)**len(w))*Q**2))//2

def predicted(w,p,z,x,m,exterior):
    # Fixed-point expression in a second coordinate system.
    b=3*Q+z+x
    def ratio(u,t,d):
        a0,b0,c0,d0=matrix(u)
        k=div(b0*Q-d0*t,a0*Q-c0*t)
        return Q+div(b,k-3*Q-d)
    h=div(Q,mul(p,p))
    def term(s):
        return mul(b,div(s,Q-s))
    if len(w)%2==0:
        return b+term(mul(ratio("213",Y[0],z),h))
    r=ratio("23",X[0],x)
    l=ratio("213",exterior[0],z)
    for _ in range(m-1):
        l=mul(l,-h)
    return b+term(mul(r,mul(h,h)))+term(l)

X=period("113231")
Y=period("3313")
Z=arm("33121",Y)

def check():
    tests=0
    for r in (3,5,7,11,15):
        u="1"+"2"*r
        w="3"+u
        p=parameter(w)
        z=period(u+"3")
        x=period(u[::-1]+"3")
        b=3*Q+z[0]+x[0]
        right=arm(u+"3"+u[:-1],X)
        R=3*Q+x[0]+right[0]
        prev={0:b,1:5*Q}
        for m in range(2,13):
            # Actual digits between the two mismatches, read left to right.
            core="2"*(r-1)+w*(m-1)+"3"+u[:-1]
            l=Y if m%2 or m==2 else Z
            points=list(peaks(core,l,X))
            assert len(points)==m
            if m==2:
                assert max(y for _,y in points)<b
            else:
                i,h=maximum(points)
                assert i==m-2
                if m%2:
                    assert R<h[0]<=h[1]<prev[1]
                else:
                    assert R>h[1]>=h[0]>prev[0]
                prev[m%2]=h[0]
                raw=predicted(w,p,z[0],x[0],m,l)
                assert abs(raw-h[0])<100000
                if r==3 and m<=7:
                    print("odd",r,m,display(h))
            tests+=1
    for r in (2,4,8,16):
        for s in (2,4,8,16):
            w="31"+"2"*r+"13"+"2"*s
            p=parameter(w)
            z=period(w[1:]+"3")
            x=period(w[:0:-1]+"3")
            b=3*Q+z[0]+x[0]
            for m,mid,k in ((s-1,"31"+"2"*r+"13",X),
                            (r,"3"+"2"*s+"3",Y)):
                assert all(y<b for _,y in peaks("2"*m+mid+"2"*m,k,k))
            # From the second 3 to just before the last 2 ahead of it
            # one period later, retaining one previous full period.
            v="3"+"2"*s+"31"+"2"*r+"1"
            points=list(peaks(v+v[:-2],z,Y))
            i,h=maximum(points)
            assert i==2
            assert abs(predicted(w,p,z[0],x[0],0,Y)-h[0])<100000
            if r==2 and s<=8:
                print("even",r,s,display(h))
            tests+=1
    print("finite examples",tests)

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    check()
