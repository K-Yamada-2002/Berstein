"""Independent exact paired-return algebra and rational list validation."""
from independent import *
import gzip
from hashlib import sha256
from math import isqrt
@lru_cache(None)
def matrix(word):
    # row-vector representation, multiply digit matrices explicitly
    a,b,c,d=1,0,0,1
    for x in map(int,word):a,b,c,d=b,a+x*b,d,c+x*d
    return ((a,b),(c,d))
def mul(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def tr(a):return tuple(zip(*a))
def discriminant(a):
    assert all(v>0 for r in a for v in r)
    assert a[0][0]*a[1][1]-a[0][1]*a[1][0]==1
    return (a[0][0]+a[1][1])**2-4
def signed(h,left,right):
    # Evaluate original bilinear form after an independent rational
    # continued-fraction transform on each of the four corners.
    signs=[]
    rows=[]
    J=(F(5,19),F(19,24))
    for x in J:
      for y in J:
        m,n=matrix(left),matrix(right)
        u=(m[0][0]*x+m[0][1],m[1][0]*x+m[1][1])
        v=(n[0][0]*y+n[0][1],n[1][0]*y+n[1][1])
        z=sum(u[i]*h[i][j]*v[j] for i in range(2) for j in range(2))
        signs.append((z>0)-(z<0));rows.append(z)
    assert signs[0] and len(set(signs))==1
    return signs[0]
def check(q,words):
    u,v,a,b,c,d=words;n=q.denominator
    h=mul(tr(matrix(u)),mul(((0,n),(n,3*n-q.numerator)),matrix(v)))
    A,B,C,D=a*2,b*2,c*2,d*2
    for j in (0,1):
      X,Y=A*j+C,B*j+D
      for p,r in ((A,B),(X,Y)):
        x,y=matrix(p),matrix(r)
        assert mul(tr(x),mul(h,y))==h
        assert discriminant(x)==discriminant(y)
      k=discriminant(matrix(A))*discriminant(matrix(X))
      if isqrt(k)**2==k:continue
      sign=signed(h,A*(j+1),Y*(j+1))
      assert sign==-signed(h,X*(j+1),B*(j+1))
      return j,sign
    raise ValueError("no independent quadratic fields")
def main():
    expected={F(n,d) for d in range(1,221) for n in range((41*d+9)//10,(113*d)//25+1)}
    raw=gzip.decompress((R/"research/2026-12-14-balanced-rational/pairs.txt.gz").read_bytes())
    count=[0,0];neg=0
    for line in raw.decode('ascii').splitlines():
        q,rule,*w=line.split();q=F(q)
        assert q in expected
        expected.remove(q)
        j,s=check(q,w);count[j]+=1;neg+=s<0
    assert not expected
    binary=check(F(41,10),['12','21','12221','22112','1221122','2212211'])
    try: check(F(41,10),['12','21','12221','22111','1221122','2212211'])
    except AssertionError:bad=True
    else:bad=False
    assert bad
    print(json.dumps(dict(sha256=sha256(raw).hexdigest(),counts=count,negative=neg,binary41=binary,mutation_rejected=bad),indent=2))
if __name__=='__main__':main()
