"""Independently check both tighter literal tangent covers from exported words."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json
import sys

import independent_witness as v

def main(filename, receipt):
    assert __debug__
    v.Q = F('1.1458655349676919'), F('1.1458655349676920')
    G=v.G
    a='122111112212122131111'+'2312'+'1'*6
    b='1113211232132112111111'+'3'+'1'*8
    r=[(v.fden(a,x)/v.fden(b,y))**2 for x in G for y in G]
    assert v.Q[0]<min(r)<=max(r)<v.Q[1]
    e=F(1,50_000_000)
    old_q=F('1.145865534'),F('1.145865536')
    assert F('.415')*max(abs(x-y) for x in old_q for y in v.Q)<F('4.3e-10')
    lo,hi=F('.00229'),F('.006')
    assert lo < G[0]**2*hi and e/lo<F('0.00000874')
    assert (e+F('4.3e-10'))/lo<F('0.00000893')
    # Convert the normalized linearization estimate to absolute height.
    # The left prefix including the unique point's initial tail has the
    # physical derivative magnitude 1/(cg+d)^2.
    D = 1/max(v.fden(a,x)**2 for x in G)
    assert F('3.13e-26') < D*hi*G[0]**30
    assert (e+F('.004')*G[1]**30)/lo < F('1e-5')
    # For an annulus witness, the first departure from 1 on either
    # side occurs after at least one and at most six initial ones.
    assert F('.191')-F('1.15')*F('.382')*F('.415')>hi
    assert F('2.15')*F('.415')*F('.382')**7<lo
    data=json.loads(Path(receipt).read_text())
    assert len(data)==2
    entry = (
        {(4,'2','1'):90950,(4,'1','2'):17694},
        {(3,'2','1'):75380,(5,'1','2'):26964,(5,'1','3'):3969,(5,'2','2'):2331},
    )
    with open(filename) as f:
        for (start,stop),info,expected in zip(((-hi,-lo),(lo,hi)),data,entry):
            assert F(info['radius'])==e
            ds=sha256()
            sections=[]
            roots=Counter()
            for _ in range(info['witnesses']):
                kind,w,z=next(f).strip().split('\t')
                assert kind=='t' and w.startswith('111') and z.startswith('111')
                u,s=w[3:],z[3:]
                k=min(len(u)-len(u.lstrip('1')),len(s)-len(s.lstrip('1')))
                roots[k,u[k],s[k]]+=1
                l,h=v.tang(u,s)
                sections.append((h-e,l+e))
                ds.update(f'{w}/{z}\n'.encode())
            assert ds.hexdigest()==info['sha256'] and roots==expected
            x=start
            for u,y in sorted(sections):
                if u<=x: x=max(x,y)
            assert x>=stop
            print(info['witnesses'],ds.hexdigest(),flush=True)
        assert not f.read()
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    main(*sys.argv[1:])
