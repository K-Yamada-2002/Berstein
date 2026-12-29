"""Same cutoff law with both orientations. Read each connector as a marked path."""
import json

from limits import arms, language, prepare, paths, starts, evaluate, G, bracket, compare, best
from families import H
from compile_paths import SHORT, P, Q
from repeat import W, X, M, Y, A, J, R, tails, short

T = H+("32113121","12131123")
assert set(T)=={w[::-1] for w in T}


def cylinders(g):
    a = paths(g)
    read,pad,distance = prepare(g,a)
    crossed = {(0,i) for i in g}
    fixed = evaluate(starts(a,read,crossed),A)
    assert fixed["ties"]==0
    rare = ("121","211")
    ordinary = evaluate(((best(a,[(1,i)]),best(a,[(0,r["3"])]))
                         for i,r in g.items() if i not in rare and "3" in r),A)
    assert ordinary["ties"]==0
    def take(q,d):
        dest = {t for i in q for c,t in a[i] if c==d}
        assert dest
        return dest
    def walk(q,w):
        for d in w:
            q = take(q,d)
        return q
    def bound(q,w):
        # One fixed prefix and then any allowed continuation from q.
        for i,d in enumerate(reversed(w),1):
            a[-i] = [(d,v) for v in q]
            q = [-i]
        return best(a,q)
    critical = []
    for v in rare:
        left,right = {(1,v)},{(0,g[v]["3"])}
        x,y = (left,right) if v=="121" else (right,left)
        assert compare(best(a,x),A[1])==0 and compare(best(a,y),tails(0)[1])==0
        decoys = []
        j = J[::-1]
        for i,d in enumerate(j):
            for c in {c for s in x for c,t in a[s]}-{d}:
                pair = (bound(take(x,c),j[:i]+c),tails(0)[1])
                decoys.append(bracket(pair)[1])
            x = take(x,d)
        assert max(decoys)<bracket(A)[0]
        if v=="121":
            assert not crossed.intersection(x)
        for w in (Y,M):
            old = y
            for k,d in enumerate(w):
                digits = {c for s in y for c,t in a[s]}
                improves = {c for c in digits if (c>d if k%2 else c<d)}
                assert improves==({"3"} if w==M and k==len(M)-1 else set())
                y = take(y,d)
        assert old==y and compare(best(a,y),(X,R))==0
        end = walk(y,X)
        if v=="211":
            assert not crossed.intersection(end)
        critical.append(dict(source=v,other_prefixes=len(decoys),
                             other_upper=G.q.decimal_bound(max(decoys),28,True),
                             x_cut=len(x),y_cycle=len(y),y_exit=len(end)))
    return dict(vertices=len(g),edges=sum(map(len,g.values())),padding=pad,
                from_twos=distance,fixed=fixed,ordinary=ordinary,critical=critical)


def both(g):
    """Overlay an automaton matching each of W M* X and rev(X) rev(M)* rev(W)."""
    patterns = [(W,M,X),(X[::-1],M[::-1],W[::-1])]
    def advance(old,d):
        pending = set()
        for n,b,i in old|{(0,0,0),(1,0,0)}:
            text = patterns[n][b]
            if text[i]!=d:
                continue
            if i+1<len(text):
                pending.add((n,b,i+1))
            elif b==2:
                return None
            else:
                pending.update(((n,1,0),(n,2,0)))
        return frozenset(pending)
    init = advance(frozenset(),"2")
    assert advance(init,"2")==init
    seed = prepare(g,paths(g))[0](""),init
    todo = [seed]
    name = {seed:"2"}
    out = {}
    for u in todo:
        i,old = u
        row = out[name[u]] = {}
        for d,j in g[i].items():
            new = advance(old,d)
            if new is None:
                continue
            dest = j,new
            if dest not in name:
                name[dest] = "v"+str(len(name))
                todo.append(dest)
            row[d] = name[dest]
    return out


def automaton():
    g = both(language(T))
    a = paths(g)
    read,pad,dist = prepare(g,a)
    base = evaluate(arms(g,a),A)
    fixed = evaluate(starts(a,read),A)
    upper = evaluate(arms(g,a),A)
    assert base["ties"]>0 and upper["ties"]>0 and fixed["ties"]==0
    cover = {}
    for mark in (P,Q):
        for rev in (False,True):
            rules = [w[::-1] if rev else w for w in SHORT+(mark,)]
            h = language(rules)
            start,_,_ = prepare(h,paths(h))
            todo = [(start(""),read(""))]
            for i,j in todo:
                for d,u in h[i].items():
                    pair = u,g[j][d]
                    if pair not in todo:
                        todo.append(pair)
            cover[rules[-1]] = len(todo)
    assert len(cover)==4
    return dict(vertices=len(g),edges=sum(map(len,g.values())),padding=pad,
                from_twos=dist,bilateral=base,fixed=fixed,after_stem=upper,products=cover)


def check():
    assert short(7,T)["tails"]==short(6)["tails"]
    assert short(8,T)["tails"]==short(8)["tails"]
    return dict(short=[short(d,T) for d in (7,8)],symmetric=cylinders(language(T)),regular=automaton())


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
