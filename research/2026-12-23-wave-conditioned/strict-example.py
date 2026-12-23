"""Independent exact rational checks of the conditioning identities."""
from fractions import Fraction as F
from random import Random

Q=1<<40

def project(r,z):
    return F(3,5)*r/(1+r)+z/5

# At equal child-to-parent axis widths 1/5, the ratio of child widths
# equals the parent width ratio. Use a child-band switch at rho=3/4.
old=(project(F(1),F(2,5)),project(F(1,2),F(1,2)))
a=(project(F(3,4),F(2,5)),project(F(1,2),F(4,5)))
b=(project(F(1),F(1,10)),project(F(3,4),F(1,2)))
new=(max(a[0],b[0]),min(a[1],b[1]))
assert old==(F(19,50),F(3,10)) and old[0]>old[1]
assert new==(F(59,175),F(5,14)) and new[0]<new[1]
print("old interval (empty)",old,"conditioned",new)

def ceil(a,b):
    return (a+b-1)//b

# Verify the exact integer formulas on random ordered width enclosures,
# signed child-bin endpoints and rational parent ratios sampled inside
# the resulting true child bin. This is independent arithmetic, not a
# replacement for the proof in README.
rng=Random(20261223)
tests=0
for _ in range(50000):
    wl=rng.randrange(1,Q);wh=rng.randrange(wl,Q+1)
    tl=rng.randrange(1,Q);th=rng.randrange(tl,Q+1)
    w=rng.randrange(wl,wh+1);t=rng.randrange(tl,th+1)
    rho=rng.randrange(1,Q+1)
    child=F(rho*t,Q*w)
    if child<1:
        c0=max(1,child.numerator*Q//child.denominator-rng.randrange(0,1000))
        c1=min(Q,ceil(child.numerator*Q,child.denominator)+rng.randrange(0,1000))
        assert F(c0,Q)<=child<=F(c1,Q)
        l=c0*wl//th;h=ceil(c1*wh,tl)
    else:
        inv=1/child
        c0=max(1,inv.numerator*Q//inv.denominator-rng.randrange(0,1000))
        c1=min(Q,ceil(inv.numerator*Q,inv.denominator)+rng.randrange(0,1000))
        assert F(Q,c1)<=child<=F(Q,c0)
        l=Q*Q*wl//(c1*th);h=ceil(Q*Q*wh,c0*tl)
    assert l<=rho<=h
    tests+=1
print("independent width-ratio integer tests",tests)
