"""Validate each arm cut uniformly over all its occurrences, not just source states."""
from guard_frontier import *
from itertools import product
import pathlib
def boundwords(E,words):
    Gs=[join(E,1),join(E,0)]
    S=[envelope(g) for g in Gs]
    # Both sides are ordinary arms in the SAME outward orientation (R).
    G={u:{d:v for d,v,m in es if not m and v[0]=='R'} for u,es in Gs[1].items() if u[0]=='R'}
    result={}
    for w in words:
        row=[]
        for k in range(len(w)):
            if w[k]!='3':continue
            val=[]
            for u in G:
                v=u
                for d in w:
                    v=G[v].get(d)
                    if v is None:break
                if v is not None:
                    a=interval(w[:k][::-1],S[0][u])[0]
                    b=interval(w[k+1:],S[1][v])[0]
                    val.append((3*I+a+b,u,v))
            if val:row.append((min(val)[0],k,len(val)))
        if row:
            l,k,occ=max(row);result[w]={"floor":str(F(l,I)),"index":k,"states":occ,"approx":l/I}
    return result
def run(source):
    j=json.load(open(source));t=F(j['target']);allw=set(x for x in j["contextual"]+j["need"]+j["exhaust"] if '@' not in x)
    W=allw|{w[::-1] for w in allw}
    Z=boundwords(graph(B,L,R),W)
    bs=[w for w,v in Z.items() if F(v['floor'])>t]
    return dict(source=source,target=str(t),validated=compact(bs),rejected=[w for w in j['need'] if w not in bs],
        validation=Z,cap=cap(B+compact(bs)))
if __name__=='__main__':
    import sys
    print(json.dumps(run(sys.argv[1]),indent=2))
