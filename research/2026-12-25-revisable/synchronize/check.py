"""Integer verification of transfer inequalities for the necessary words."""
from fractions import Fraction as F
import importlib.util
import json
from pathlib import Path

path = Path(__file__).resolve().parents[1]/'turns'/'check.py'
spec = importlib.util.spec_from_file_location('integer_convex',path)
turns = importlib.util.module_from_spec(spec)
spec.loader.exec_module(turns)


def lower(w):
    a,b = F(5,19),F(19,24)
    for d in reversed(w):
        a,b = 1/(int(d)+b),1/(int(d)+a)
    return a


def grammar(cut):
    words = []
    margins = {}
    for u,v in [('1','1'),('13','2'),('12','22'),('12','23')]:
        h = 3 + lower(u) + lower(v)
        if h > cut:
            w = u[::-1]+'3'+v
            words.extend([w,w[::-1]])
            margins[w] = str(h)
    bans = sorted(set(words))
    assert all(w[::-1] in bans for w in bans)
    prefix = sorted({w[:k] for w in bans for k in range(len(w))})
    def step(s,d):
        p = s+str(d)
        if any(p.endswith(w) for w in bans):
            return -1
        return prefix.index(max((w for w in prefix if p.endswith(w)),key=len))
    return bans, margins, [[step(s,d) for d in (1,2,3)] for s in prefix]


def certify(cut,dim,m=64,n=32):
    bans,margins,G = grammar(cut)
    P = [[turns.step(d*m+k,m,m,m,2*dim) for d in (1,2,3)] for k in range(m+1)]
    def run(w):
        return [[sum((a*w[i][s]+b*w[j][s]+c-1)//c
                     for (i,j,a,b,c),s in zip(r,edges,strict=True) if s>=0)
                 for edges in G] for r in P]
    cert = turns.certificate([[turns.D]*len(G) for _ in range(m+1)],run,n)
    assert 3*dim<2
    return dict(cap=str(cut),bans=bans,height_lower=margins,
                exponent=str(dim),mesh=m,states=len(G),
                height_upper=str(3*dim/2),budget=str(2-3*dim),**cert)


if __name__ == '__main__':
    print(json.dumps([certify(F('4.103'),F(327,500)),
                      certify(F('4.116'),F(33,50))], indent=2))
