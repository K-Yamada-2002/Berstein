"""Sharp common guard with ANY bound on the lengths of the forbidden words."""
import json

from limits import (language, paths, prepare, arms, starts, evaluate, REF, G, best,
                    bracket, equivalent, compare, inputs)
from compile_paths import SHORT, P, Q

W, M, X = "23132112131122", "131122", "131123"
Y, R = "1122", "1323"
J = "231321121"
A = REF["A"]
assert W==J+"3"+Y and Q==W+M[:-1] and M[:-1]==X[:-1]


def tails(n):
    return A[1], (Y+M*n+X,R)


def short(d,words=SHORT):
    rules = [v for v in words if len(v)<=d]
    g = language(rules) if rules else {"":{a:"" for a in "123"}}
    a = paths(g)
    read,_,_ = prepare(g,a)
    l,h,pair = max((*bracket(p),p) for p in arms(g,a))
    value = evaluate(arms(g,a),pair)
    fixed = evaluate(starts(a,read),pair)
    guard = evaluate(arms(g,a),pair)
    assert value["ties"]>0 and guard["ties"]>0 and not fixed["ties"]
    return dict(length=d,words=len(rules),vertices=len(g),tails=pair,
                lower=G.q.decimal_bound(l,36),upper=G.q.decimal_bound(h,36,True),
                fixed=fixed["other_upper"],tests=guard["tests"])


def marker():
    assert P=="2131122"+X and W.endswith("2131122") and (W+M).endswith("2131122")
    assert max(map(len,SHORT+(P,Q)))==19<4*len(M)
    assert compare((J[::-1],"3132"),A[1])==0
    for n in range(5):
        text = W+M*n+X
        w = "2313"*6 + text + R*6
        for v in SHORT+(P,Q):
            hits = [k-24 for k in range(len(w)) if w.startswith(v,k)]
            assert hits==([len(text)-len(P)] if v==P else [0] if v==Q else [])
        assert len(text)==20+6*n
    assert R[::-1] in R+R and "2313" in R+R


def force(g,i,w):
    # Return to the same parity. Record what else is possible at the last digit.
    for k,d in enumerate(w):
        choices = set(g[i])
        better = {e for e in choices if (e>d if k%2 else e<d)}
        assert better==({"3"} if w==M and k+1==len(w) else set())
        i = g[i][d]
    return i


def decisive(n):
    assert n in (0,1)
    g = language(SHORT+(W+X,)*n)
    a = paths(g)
    read,_,_ = prepare(g,a)
    v = "121" if not n else J
    t = g[v]["3"]
    end = force(g,t,Y)
    assert end==("2" if not n else W)
    if not n:
        assert force(g,end,M)==end
        assert compare(best(a,[(0,end)]),(X,R))==0
    report = {}
    for label in ("bilateral","after_stem"):
        if label!="bilateral":
            f = evaluate(starts(a,read),A)
            assert f["ties"]==0
            report["fixed"] = f
        peak = best(a,[(1,v)]),best(a,[(0,t)])
        assert equivalent(peak,tails(n)) and compare(peak[0],A[1])==0
        rest = ((best(a,[(1,i)]),best(a,[(0,row["3"])]))
                for i,row in g.items() if i!=v and "3" in row)
        report[label] = evaluate(rest,A)
        assert report[label]["ties"]==1
    return report


def loop():
    g = language(SHORT+(W+X,))
    assert g[Q]["2"]=="2" and len(g)==64
    for n in range(4):
        text = W+M*n
        assert [i for i in range(len(text)) if text.startswith("23",i)]==[0]
        assert [text[i:] for i in range(1,len(text))
                if any(w.startswith(text[i:]) for w in SHORT+(W+X,))]==["2"]
    g[Q]["2"] = W
    a = paths(g)
    read,pad,dist = prepare(g,a)
    base = evaluate(arms(g,a),A)
    fixed = evaluate(starts(a,read),A)
    guard = evaluate(arms(g,a),A)
    assert base["ties"]>0 and guard["ties"]>0 and not fixed["ties"]
    for v in (P,Q):
        h = language(SHORT+(v,))
        seed = prepare(h,paths(h))[0](""),read("")
        todo = [seed]
        for i,j in todo:
            for d,u in h[i].items():
                pair = u,g[j][d]
                if pair not in todo:
                    todo.append(pair)
    return dict(vertices=len(g),edges=sum(map(len,g.values())),padding=pad,
                from_twos=dist,bilateral=base,fixed=fixed,after_stem=guard)


def series():
    a,b,c,d = 1,0,0,1
    for k in map(int,M):
        a,b,c,d = b,a+k*b,d,c+k*d
    assert (a,b,c,d)==(18,43,23,55) and a*d-b*c==1
    assert a+d==73 and 73**2-4==25*213
    assert compare((X,R),("",M))>0 and compare((X,R),(M+X,R))>0
    assert equivalent(A,(A[1],(Y,M)))
    sample = []
    last = 5
    for n in range(6):
        l,h = bracket(tails(n))
        assert bracket(A)[1]<l<=h<last
        last = l
        sample.append(dict(n=n,minimum_length=9 if n==0 else 14+6*n,
                           lower=G.q.decimal_bound(l,42),upper=G.q.decimal_bound(h,42,True)))
    return sample


def check():
    inputs()
    marker()
    return dict(short=[short(d) for d in range(3,9)],
                bounds=[decisive(k) for k in (0,1)],
                finite=series(),loop=loop())


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(check(),indent=2))
