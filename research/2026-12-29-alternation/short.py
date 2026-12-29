"""Exact integer period tests at lengths 1 through 67."""
from collections import Counter
from functools import cache
from scope import Arm, HERE, DIGITS
from levels import (A,B,Z,X,F,U,V,expand,pair,hull,matrix,
                    height,shift,CAP,json)

hull = cache(hull)

FIXED = expand(B,15)
AFTER = expand(A,14)
LEFT, RIGHT = map(lambda ab:height(*ab),pair(3))


@cache
def extent(w):
    a,b,c,d = matrix(w)
    return sorted([F(a+5*b,c+5*d), F(5*a+6*b,5*c+6*d)])


def limits():
    assert FIXED==expand(Z,15)
    assert len(AFTER)==14
    graph = Arm()
    out = []
    for i,d in enumerate(U+U):
        for e in DIGITS:
            if e==d or (e<d)!=(i%2==0):
                continue
            word = (U+U)[:i]+e
            if graph.vertex(word) is None:
                continue
            low = hull(graph.greedy(word,False))[0]
            if low <= hull(X)[1]+F("3e-10"):
                out.append(word)
    assert out==[AFTER]
    return dict(inward=FIXED, outward=AFTER)


def score(w):
    """Squares of the maximum and of the height at the initial digit."""
    n = len(w)
    a,b,c,d = matrix(w)
    disc = (a+d)**2-4*(-1)**n
    denominators = [matrix(w[i:]+w[:i])[1] for i in range(n)]
    lo = min(denominators)
    return (F(disc,lo**2), F(disc,denominators[0]**2),
            denominators.index(lo),denominators.count(lo))


def in_gap(s):
    if LEFT[1]**2<s<RIGHT[0]**2:
        return True
    assert s<LEFT[0]**2 or s>RIGHT[1]**2
    return False


def verify(p, champion, count):
    if champion:
        assert len(champion)==p
        top,center,idx,peaks = score(champion)
        assert in_gap(center) and top<=CAP**2 and peaks==1
        assert idx==(9 if p<=48 else 18)
    else:
        top = CAP**2
    accepted = set()

    def direct(w):
        count["direct"] += 1
        h,s,_,_ = score(w)
        if h<=top and in_gap(s):
            accepted.add(w)

    for n in range(1,1+(p+8)//9):
        middle = "3"+U*n
        block = FIXED[::-1]+middle+AFTER
        if len(block)>=p:
            if block[p:]==block[:-p]:
                repeat = block[:p]*17
                direct(repeat[15:15+p])
            else:
                count["incompatible"] += 1
            continue
        low = hull(shift(Z if n%2 else B,V*n))[0]
        todo = [(AFTER,FIXED)]
        while todo:
            u,v = todo.pop()
            used = len(middle)+len(u)+len(v)
            if used==p:
                direct(middle+u+v[::-1])
                continue
            a,b = extent(u)
            c,d = extent(v)
            if b<hull(A)[0] or c>hull(Z)[1] or d<hull(B)[0]:
                count["outside"] += 1
                continue
            f,g = extent(V*n+v)
            if (3+max(hull(A)[0],a)+max(low,f))**2>top:
                count["higher"] += 1
                continue
            count["split"] += 1
            if b-a>g-f:
                todo.extend((u+e,v) for e in DIGITS)
            else:
                todo.extend((u,v+e) for e in DIGITS)
    assert accepted==({champion} if champion else set()),(p,accepted)
    return str(top) if champion else None


def check():
    table = (HERE/"short.txt").read_text().splitlines()
    assert len(table)==28
    count = Counter()
    words = [""]*39+table
    pre = limits()
    scores = [verify(i,w,count) for i,w in enumerate(words,1)]
    return dict(fixed=pre, totals=dict(count), squares=scores[39:])


if __name__=="__main__":
    print(json.dumps(check(),indent=2))
