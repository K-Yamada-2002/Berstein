"""Check both sides of the joint gap. Run python3 -BS check.py, with assertions."""
from collections import Counter
from fractions import Fraction as F
import json

from pair import (Chart, FULL, HIGH, LOW, edges, expand, hull, inv, matrix, mul,
                  norm, peak, reverse, trim)
from endpoints import MINUS, OUTER, PLUS, equal, prefix, crossing, patterns


def seed(t):
    """Any continuation can be made into a marked extremizer at q."""
    u,v = "21221122211222","12122211222112"
    m = norm(mul(inv(matrix(v)),mul((-10,11,0,10),matrix(u))))
    i = t.ids["22","2112",m]
    assert i in t.main
    for s,w in enumerate((v,u)):
        nodes = {i}
        for k in w[::-1]:
            nodes = {j for d,j in expand(t.bwd,nodes,s) if d==k}
            assert nodes
        assert F(1,matrix(w)[3]**2)<F(1,10000)
    return [u,v,list(m)]


def exceptions(t):
    assert len(t.parts)==3
    p = "111323"
    for part in t.parts[1:]:
        u = i = min(part)
        w = ["",""]
        for _ in part:
            ((k,s,i),) = t.fwd[i]
            w[s] += k
        assert i==u and all(len(z)==len(p) and z in p+p for z in w)
    # Also check the exceptional tails cannot occur in the large component.
    for s in (0,1):
        nodes = t.main
        for k in p*10:
            nodes = {j for d,j in expand(t.fwd,nodes,s) if k==d}
        assert not nodes


def lower(t):
    assert t.rules==FULL and len(t.main)==875
    stats = dict(t.stats,seed=seed(t))
    (a,b),(c,d) = MINUS
    lo,hi = (3+x+y for x,y in zip(hull(prefix((a,b))),hull(prefix((c,d)))))
    assert F("4.099065623213021123332497")<lo<hi<F("4.099065623213021123332498")
    # Each combination comes from independent continuations of this one edge.
    records = []
    count = 0
    for i,row in t.fwd.items():
        for k,s,j in row:
            if k!="3":
                continue
            count += 1
            x,y = t.tail(True,i,s,False),t.tail(False,j,s,False)
            if 3+hull(prefix(x))[1]+hull(prefix(y))[1]<F("4.099"):
                continue
            if equal(x,MINUS[1]):
                x,y = y,x
            assert equal(x,MINUS[0]) and equal(y,MINUS[1])
            assert i in t.main
            records.append([i,s,j])
    assert len(records)==4
    # The two tails belong to distinct quadratic fields.
    for (u,v),r,m in zip(MINUS,(2,138446),(140,24)):
        a,b,c,d = matrix(v)
        assert (a-d)**2+4*b*c==m*m*r
    return dict(stats,threes=count,maxima=sorted(records))


def follow(t,back,i,s,p,w=("","")):
    if not p:
        yield i,w
        return
    for k,h,j in (t.bwd if back else t.fwd)[i]:
        if h!=s or k==p[0]:
            u = list(w)
            u[h] += k
            yield from follow(t,back,j,s,p[1:] if s==h else p,tuple(u))


def paths(t,w):
    index = peak(w)[1]
    for i,row in t.fwd.items():
        for k,s,j in row:
            if k!="3":
                continue
            for l,x in follow(t,True,i,s,w[:index][::-1]):
                for r,y in follow(t,False,j,s,w[index+1:]):
                    yield l,tuple(x[h][::-1]+("3" if h==s else "")+y[h] for h in (0,1)),r


def forced(t,l,w,r):
    for s,z in enumerate(w):
        for j,k in enumerate(z):
            if k=="3":
                x = t.tail(True,l,s,True,z[:j][::-1])
                y = t.tail(False,r,s,True,z[j+1:])
                yield 3+hull(prefix(x))[0]+hull(prefix(y))[0]


def pair_bound(t,l,w,r):
    flip = (0,1,1,0)
    for s in (1,0):
        a = t.vertices[l][2]
        m = a if s else inv(a)
        for i,k in enumerate(w[s]):
            if k!="3" or not equal(t.tail(False,r,s,True,w[s][i+1:]),OUTER):
                continue
            for j,d in enumerate(w[1-s]):
                if d!="3" or not equal(t.tail(True,l,1-s,True,w[1-s][:j][::-1]),OUTER):
                    continue
                src = mul(matrix(w[s][:i]),flip)
                dst = mul(matrix(w[1-s][:j]),flip)
                if norm(mul(inv(dst),mul(m,src)))==(362,266,97,71):
                    return [s,i,j]
    raise AssertionError("unresolved pair")


def upper(t):
    assert len(t.rules)==33 and len(t.main)==817
    cases,active = Counter(),[]
    for w in sorted(FULL-t.rules):
        cases[w] = 0
        for l,u,r in paths(t,w):
            cases[w] += 1
            if max(forced(t,l,u,r))>PLUS:
                continue
            source,i,j = indices = pair_bound(t,l,u,r)
            marker = "12331213212"
            assert (u[source]==marker and i==7) or (u[1-source]==marker[::-1] and j==3)
            active.append([w,l,list(u),r,indices])
    assert sum(cases.values())==36 and len(active)==4
    return dict(t.stats,cases=cases,active=active,crossing=crossing())


def recover(small,large,limit=10000):
    """Finite blocks avoiding the six additional factors, read on the large chart."""
    starts = [(i,"","") for i in large.fwd]
    ids = {v:i for i,v in enumerate(starts)}
    raw = {}
    for v in starts:
        i,p,q = v
        row = []
        for k,s,j in large.fwd[i]:
            d = small.trans[p if s else q]
            if k not in d:
                continue
            z = (j,d[k],q) if s else (j,p,d[k])
            if z not in ids:
                ids[z] = len(starts)
                starts.append(z)
                assert len(starts)<limit
            row.append((k,s,ids[z]))
        raw[ids[v]] = row
    core = reverse(trim(reverse(trim(raw))))
    change = {}
    for h in core:
        i,p,q = starts[h]
        change[h] = small.ids[p,q,large.vertices[i][2]]
    assert len(core)==len(small.fwd) and set(change.values())==set(small.fwd)
    for i,row in core.items():
        assert sorted((k,s,change[j]) for k,s,j in row)==sorted(small.fwd[change[i]])
    return dict(states=len(raw),edges=edges(raw),core=len(core),core_edges=edges(core))


def loops(t):
    ml,mr,left,right,_,_ = patterns()
    roots = []
    for p,m,yx in (("3331213",ml,left),("33",mr,right)):
        i = start = t.ids[p,p,m]
        assert i in t.main
        pos = [0,0]
        for _ in range(sum(map(len,yx))):
            s = t.fwd[i][0][1]
            (j,) = (j for k,h,j in t.fwd[i] if s==h and yx[s][pos[s]]==k)
            pos[s] += 1
            i = j
        assert i==start and pos==[6,6]
        roots.append(i)
    return roots


def marked(small):
    t = Chart(LOW,marked=True)
    change = {i:small.ids[t.vertices[i]] for i in t.fwd}
    assert len(t.parts)==1 and set(change.values())==small.main
    for i,row in t.fwd.items():
        assert sorted((k,s,change[j]) for k,s,j in row)==sorted(small.fwd[change[i]])
    return dict(vertices=t.stats["vertices"],core=len(t.fwd),core_edges=edges(t.fwd))


def main():
    if not __debug__:
        raise RuntimeError("this checker requires assertions")
    small,large = Chart(LOW),Chart(HIGH)
    exceptions(small)
    exceptions(large)
    result = dict(lower=lower(small),upper=upper(large),
                  restore=recover(small,large),loops=loops(small),marked=marked(small))
    print(json.dumps(result,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
