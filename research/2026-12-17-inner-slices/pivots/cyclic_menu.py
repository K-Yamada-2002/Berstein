"""Produce an exact non-slide test for the C12 cyclic menu."""
import json
from itertools import product
from coupled_returns import *

def main():
    z='2'+'1'*8
    assert mm(z)==(21,34,55,89) and context(z)=='111'
    # First return witnesses need not be all ones. Compute the shortest
    # qualifying p that has a non-1; then verify directly w=pz and v=zp.
    for n in range(1,10):
        hit=[]
        for y in product('123',repeat=n-1):
            p='1'+''.join(y)
            if p=='1'*n or context(p)!='111':continue
            w,v=p+z,z+p
            assert context(w)==context(v)=='111'
            A,B=reverse_matrix(w),reverse_matrix(v)
            assert mul(mm(z),A)==mul(B,mm(z))
            hit.append([p,w,v])
        if hit:break
    assert hit
    # Independent choices are not governed by the diagonal conjugacy.
    a,b=hit[0][1:]
    c='1'+z; d=z+'1'
    assert mul(mm(z),mm(a))!=mul(mm(d),mm(z))
    print(json.dumps(dict(conjugator=z,length=n,first=hit[:8],count=len(hit)),indent=2))
if __name__=='__main__': main()
