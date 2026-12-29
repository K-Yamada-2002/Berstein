"""Bounded observation of both sides, at the two activations only."""
from collections import defaultdict
from functools import lru_cache
from hashlib import sha256

from exits import ALL, Graph, Ordinary, START, ADJ, above, LOW, UP, extremal, HERE, sys, json
from models import J

A = Ordinary(False)
G = Graph(0,ALL)
VERTICES = defaultdict(list)
for s in sorted(G.live):
    VERTICES[G.nodes[s][0]].append(s)


@lru_cache(None)
def tail(i,w,low):
    return extremal(G,[i],w,low)


def isolated(row,low):
    m,u,i,z,q,n = row
    assert len(u)==len(q)>0
    for s in VERTICES[m]:
        j,c = G.run(s,u[::-1]+z+q,True)
        if j not in G.live or c!=[len(u)+9]:
            continue
        v,_ = G.run(s,u[::-1])
        assert G.nodes[v][0]==i and G.nodes[j][0]==n
        a = tail(~s,z[:3][::-1]+u,low)
        b = tail(j,z[4:]+q,low)
        if low!=above(a,b):
            return dict(vertices=(s,j),arms=(a,b))
    return None


def classify(row):
    # 0: universally safe, 1: straddling, 2: universally high.
    m,u,i,z,q,n = row
    x,y = z[:3][::-1]+u,z[4:]+q
    l,h = J(x)
    a,b = J(y)
    if 3+h+b<LOW or not above(A.tail(~m,x),A.tail(n,y)):
        return 0
    if 3+l+a>UP or above(A.tail(~m,x,True),A.tail(n,y,True)):
        return 2
    return 1


def extend(rows):
    for a,p,i,z,q,b in rows:
        for d,m in A.g[~a]:
            for e,n in A.g[b]:
                yield ~m,p+d,i,z,q+e,n


def check():
    assert len(G.live)==len(G.core())==47
    base,open_rows = [],[]
    for i,z in sorted(START.items()):
        j = i
        for d in z:
            j = ADJ[j][int(d)-1]
            assert j>=0
        t = (i,"",i,z,"",j)
        base.append((i,classify(t)))
        if classify(t)==1:
            open_rows.append(t)
    results = []
    for k in range(1,13):
        raw = sha256()
        count = [0,0,0]
        change,next_rows = None,[]
        for row in extend(open_rows):
            idx = classify(row)
            count[idx] += 1
            if idx==1:
                next_rows.append(row)
                witness = isolated(row,False)
                assert witness is not None
                raw.update((json.dumps([row,witness],sort_keys=True)+"\n").encode("ascii"))
            if idx==0 and not change:
                low = isolated(row,True)
                if low:
                    change = dict(row=row,low=low)
        assert change and len(set(next_rows))==count[1]
        open_rows = next_rows
        results.append(dict(k=k,counts=count,digest=raw.hexdigest(),strict=change))
    for row in open_rows:
        if low:=isolated(row,True):
            return dict(base=base,rounds=results,last=dict(row=row,low=low))
    raise AssertionError("no final example")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    d = check()
    out = json.dumps(d,indent=2,sort_keys=True)+"\n"
    if sys.argv[1:]==["--print"]:
        print(out,end="")
    else:
        assert len(sys.argv)==1 and (HERE/"windows.json").read_text()==out
        print(d["base"])
        for r in d["rounds"]:
            print(r["k"],r["counts"])
