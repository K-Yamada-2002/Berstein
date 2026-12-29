"""First landings for two active cores, each with a required preceding digit."""
from collections import Counter, defaultdict
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"2026-12-28-run"))
import marks

a,d = marks.a,marks.d

A,B = "11312112","21311231"
FIRST = (8,27)
OTHER = (11,13,22,30,31,33)
SECOND = (7,18,19,20)
RULES = ((FIRST,"2",A,""),(OTHER,"2",A,""),(SECOND,"1",B,""))
DELETE = marks.DELETE


def roots(chart):
    for v,digit,states in ((17,2,FIRST+OTHER),(21,1,SECOND)):
        assert v not in (1,32)
        assert sorted((i,p) for i in range(34)
                      for p,j in enumerate(chart.adj[i],1) if j==v)==sorted((i,digit) for i in states)


def parts(rules):
    return [(s,tuple(map(int,t)),tuple(map(int,w)),tuple(map(int,p))) for s,t,w,p in rules]


def conditions(root,rules):
    c,q = d.plan.chart(root),a.Chart(root)
    roots(c)
    words = parts(rules)
    # widths uses only the first seven active digits. Padding is
    # confined to that call. Check the real remaining lengths below.
    visits,limits = a.widths(q,[(s,t,w+(1,1,1),()) for s,t,w,p in words])
    tests = defaultdict(list)
    for n,(src,trigger,core,post) in enumerate(words):
        path = marks.core_path(c,rules[n])
        assert all(q.follow(i,trigger)==path[0] for i in src)
        assert (8 if trigger else 9)<=len(core)<=18
        for k,v in enumerate(core[:8]):
            for t in q.ends(path[k]):
                if q.adj[t][v-1]<0:
                    continue
                assert c.active[t] & (1<<v)
                if k>=3 and not any((n,k,t,h) in limits for h in range(a.N)):
                    continue
                p = len(core)-k
                assert 3<=p<=18
                tests[p,t].append((n,k,q.interval(t,core[k:]+post)))
    assert min(p for p,t in tests)==3
    return c,q,tests,visits,limits


def plan(root,dest,rules=RULES,deletions=DELETE):
    c,q,tests,visits,limits = conditions(root,rules)
    rows = []
    count = Counter()
    for name in ("bres","lowres"):
        with (root/name).open("rb") as stream:
            for line in stream:
                if name=="lowres" and not line.startswith((b"3 ",b"4 ")):
                    continue
                p,row,*segments = map(int,line.split())
                g,z = divmod(row,a.W)
                i,j = divmod(g//2,a.N)
                r = q.ratio[z:z+2]
                for side,(t,other) in enumerate(((i,j),(j,i))):
                    for n,k,tail in tests.get((p,t),()):
                        if k>=3:
                            v = limits.get((n,k,t,other),0)
                            if (v*a.Q<r[0]*a.U if side else v*r[1]<a.U*a.Q):
                                continue
                        partner = q.partner(other,0 if side else g%2)
                        for l,h in zip(segments[::2],segments[1::2]):
                            for u in range(l,h):
                                count[p] += 1
                                if a.feasible(r,side,g%2,tail,partner,u):
                                    rows.append((row,u,side,k,n))
    counts = Counter((n,k) for _,_,_,k,n in rows)
    rows.extend((i,z,0,0,-1) for i,z in deletions)
    rows.sort()
    assert all(x!=y for x,y in zip(rows,rows[1:]))
    assert not any(row==62405 for row,*_ in rows)
    with dest.open("w",encoding="ascii") as stream:
        print(*c.active,file=stream)
        print(len(rules),file=stream)
        for src,trigger,core,post in rules:
            print(len(src),*src,trigger or "-",core,post or "-",file=stream)
        print(len(rows),file=stream)
        for row in rows:
            print(*row,file=stream)
    return dict(paths=visits,combinations=len(limits),unit=a.U,
                comparisons=[count[i] for i in range(3,19)],
                per_prefix=[[counts[n,k] for k in range(8)] for n in range(len(rules))],
                deleted=len(deletions),flags=len(rows),sha256=d.plan.filehash(dest))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(plan(Path(sys.argv[1]),Path(sys.argv[2])),indent=2))
