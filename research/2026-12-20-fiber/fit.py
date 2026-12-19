"""Optional numerical search. Never imported by the proof checker."""
from math import comb
import numpy as np

from check import BOUNDS, read_vector, core, binary
from transfer import verify
from fractions import Fraction as F


def iterate(edges,s,m,v=None,rounds=280):
    def nodes(a):
        ij = [(i,row[a]) for i,row in enumerate(edges) if row[a]>=0]
        return np.array(ij).T.tolist() if ij else ([],[])

    def trans(d):
        h = 2*d+1
        a = 2*s
        mat = np.zeros((m+1,m+1))
        for k in range(m+1):
            val = (2/h)**a
            for n in range(m+1):
                mat[n,k] = val
                val *= (a+k+n)/((n+1)*h)
        t = np.zeros_like(mat)
        for k in range(m+1):
            for j in range(k+1):
                t[j,k] = comb(k,j)*(-4/h)**j
        return mat@t

    data = [(nodes(d-1),trans(d)) for d in (1,2,3)]
    if v is None:
        v = np.zeros((len(edges),m+1))
        v[:,0] = 1
    for step in range(rounds):
        out = np.zeros_like(v)
        for (i,j),a in data:
            if i:
                out[i] += v[j]@a.T
        rho = np.sum(out[:,0])/len(edges)
        out /= rho
        delta = np.max(np.abs(v-out))
        v = out
        if delta<2e-15:
            break
    return rho,v


def search(edges,name,m=31):
    x,y = .238,.24
    a,v = iterate(edges,x,m,rounds=650)
    for _ in range(7):
        b,v = iterate(edges,y,m,v,rounds=800)
        if abs(b-1)<1e-14:
            break
        x,y,a = y,y-(b-1)*(y-x)/(b-a),b
    b,v = iterate(edges,y,m,v,rounds=1600)
    vec = [[round(float(x)*10**23) for x in row] for row in v]
    print(name,y,"matches stored integers",vec==read_vector(name))
    for k,s in enumerate(BOUNDS[name]):
        print(verify(edges,vec,F(s),k==0))


if __name__=="__main__":
    search(core()[0],"fiber")
    search(binary()[0],"bin4")
