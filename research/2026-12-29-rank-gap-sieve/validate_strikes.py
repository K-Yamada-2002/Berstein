"""Independent dyadic lower bounds on every proposed strike, including unfinished searches."""
from fractions import Fraction
from functools import lru_cache
import json,sys,hashlib
Q=1<<64
@lru_cache(maxsize=300000)
def box(w):
    # Iterate directly from the far end, with different fixed-point arithmetic.
    l,h=Q//4,(4*Q+4)//5
    for a in reversed(w):
        d=int(a);l,h=Q*Q//(d*Q+h),(Q*Q+d*Q+l-1)//(d*Q+l)
    return l,h
for path in sys.argv[1:]:
    b=json.load(open(path));t=Fraction(b['point'])
    B=b['banned_words'];assert len(B)==len(set(B))==b['bans']
    assert set(B)=={w[::-1] for w in B}
    low=None
    for w in B:
        m=max(3*Q+box(w[:i][::-1])[0]+box(w[i+1:])[0] for i,d in enumerate(w) if d=='3')
        assert m*t.denominator>Q*t.numerator,(w,m,t)
        low=m if low is None else min(low,m)
    print(json.dumps(dict(point=b['point'],count=len(B),min_dyadic_lower=str(Fraction(low,Q)),input_sha256=hashlib.sha256(open(path,'rb').read()).hexdigest())))
