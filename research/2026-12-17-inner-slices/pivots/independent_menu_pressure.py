"""A compact pressure certificate for independent choices in a conjugate menu."""
import json
from fractions import Fraction as F
from itertools import product
from coupled_returns import mm, reverse_matrix, mul
from bottlenecks import context
S=10**12
z='211111111'
m=mm(z)
def weight(w):
    _,_,c,d=reverse_matrix(w)
    q=1/(d+c*F(4,5))
    ref=q.numerator**51*S**50
    den=q.denominator**51
    a,b=0,S+1
    while b-a>1:
        t=(a+b)//2
        if t**50*den<=ref:a=t
        else:b=t
    assert a**50*den<=ref<(a+1)**50*den
    return F(a,S)

def main():
    W={'1'}|{p+'111' for n in range(5) for ds in product('123',repeat=n)
             if '131' not in ('1'+(p:=''.join(ds))+'111')}
    C=sorted(w for w in W if not any(w[:k] in W for k in range(1,len(w))))
    assert len(C)==40 and all(w.endswith('1') for w in C)
    assert all(context('111'+w) is not None for w in C)
    p2=sum(weight(a+b) for a,b in product(C,repeat=2))
    assert p2==F(256606680351,250000000000)>1
    for a,b in product(C,repeat=2):
        assert '131' not in '111'+a+b+'111'+z
    assert context('111')=='111' and context(z)=='111'
    pads=weight('111')**2*weight(z)
    k=1
    while p2**k*pads<=1:k+=1
    assert p2**(k-1)*pads<=1<p2**k*pads
    for p in ('111'+C[0]*2+'111','111'+C[-1]*2+'111'):
        assert mul(m,mm(p+z))==mul(mm(z+p),m)
    bound=p2**k*pads
    print(json.dumps(dict(code=C,two_step_sum=str(p2),weak_pad_lower=str(pads),double_blocks=k,
                          symbols_power=[len(C),2*k],pressure_lower_1e9=bound*10**9//1),indent=2))

if __name__=='__main__':main()
