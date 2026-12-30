"""An inward displacement. Two ordered lists replace tests of every pair."""
import json
from paired import S,A,z,inner

T=-691053433000
U=7656077535000
KL,KH=3*S-2*A-2,3*S-2*A
H=U*KL**2//(S*S)

assert 0<KL<KH and H*S**2<=U*KL**2<U*KH**2<(H+2)*S**2
assert (2*(T*S)**2+2*(KH*U)**2)*10**16<2099064**2*S**4


def test(name):
    v=sorted((z(a)-3,z(b)+3) for a,b,w in inner(name,780))
    assert all(-S//10<a<b<S//8 for a,b in v)
    assert all(b<l for (_,b),(l,_) in zip(v,v[1:]))
    assert 0<H<S//100 and -S//100<T<0
    def eq(x,y):
        return (x-y)*S*S+((x+y)*T+U*S)*S+x*y*H
    j=n=0
    gap=S**3
    for l,r in v:
        while j<len(v) and eq(l,v[j][1])>0:
            j+=1
        if j:
            gap=min(gap,eq(l,v[j-1][1]))
        if j<len(v):
            gap=min(gap,-eq(r,v[j][0]))
        n+=j
    # Error from rounding H is smaller than 2*S**2.
    assert gap-2*S**2>3*S**3//10**10
    return dict(model=name,words=len(v),positive=n,negative=len(v)**2-n,
                margin=(gap-2*S**2)//(S*S))


if __name__=="__main__":
    print(json.dumps([test(name) for name in ("cp35","nine")],indent=2))
