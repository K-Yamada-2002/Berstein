"""Minimize the remote maximum after excluding k consecutive active digits."""
from functools import lru_cache
from itertools import product

from ceilings import ADJ, F, HERE, MASKS, SHORT, bare, eight, evaluate, json
from frontier import clauses


def resets():
    paths = {16:""}
    while True:
        added = {}
        for i,row in enumerate(ADJ):
            if i in paths:
                continue
            for d,j in enumerate(row,1):
                if j in paths and not MASKS.get(i,0)&(1<<d):
                    added[i] = str(d)+paths[j]
                    break
        if not added:
            break
        paths.update(added)
    assert set(range(34))-paths.keys()=={25,28}
    assert ADJ[25]==(26,-1,-1) and ADJ[28]==(29,-1,-1)
    assert len(eight.old.SIMPLE)==11
    for sources,digit,core,post in eight.old.SIMPLE:
        assert len(digit)<=1 and core and not {25,28}.intersection(sources)
        for v in sources:
            for d in map(int,digit):
                v = ADJ[v][d-1]
                assert v in (17,21)
            assert MASKS.get(v,0)&(1<<int(core[0]))
    for word,end in (("1111",1),("331",32),("2",16)):
        v = 16
        for d in map(int,word):
            assert not MASKS.get(v,0)&(1<<d)
            v = ADJ[v][d-1]
            assert v>=0
        assert v==end
    return paths


def audit_graph(data):
    nodes,edges,live = data
    assert nodes[16][0]==16 and (16,2,16) in edges
    assert {1,16,32}<=live
    for forward in (True,False):
        seen = {16}
        steps = 0
        while seen!=live:
            other = ({j for i,d,j in edges if i in seen} if forward else
                     {i for i,d,j in edges if j in seen})
            assert other-seen
            seen.update(other)
            steps += 1
    return steps


def main():
    resets()
    entries = json.loads((HERE/"entrances.json").read_text())
    assert all(not MASKS.get(i,0) for i in entries["states"])
    old = json.loads((SHORT/"frontier.json").read_text())
    old8 = json.loads((eight.old.HERE.parent/"2026-12-29-paths/eight.json").read_text())
    count = 0
    bare_count,pad_limit = 0,0

    @lru_cache(None)
    def value(words):
        nonlocal count,pad_limit
        data = eight.build(words)
        pad_limit = max(pad_limit,audit_graph(data))
        count += 1
        return evaluate(data,False)[:2]

    (base,high),base_pair = value(())
    result = []
    for k in range(1,9):
        vocab = eight.possible(k)
        before = old[k-1]["levels"] if k<8 else old8["levels"][1:]
        if k<8:
            families = clauses(k)
        else:
            assert eight.OTHER==((23,),(9,),(6,17),(13,),(59,),(66,))
            order = ((23,),(9,),(6,17),(59,),(13,),(66,))
            families = [eight.SINGLE]+[order[:p] for p in range(2,7)]
        assert len(families)==len(before)

        def select(row):
            return tuple(vocab[i] for i in sorted(row))

        levels = []
        prev = base
        for p,(rows,t) in enumerate(zip(families,before),1):
            assert all(row and set(row)<=set(range(len(vocab))) for row in rows)
            terms = sorted({tuple(sorted(set(u))) for u in product(*rows) if len(set(u))<=p})
            assert terms and all(len(u)==p for u in terms)
            vals = [value(select(row)) for row in terms]
            (lo,hi),pair = min(vals)
            assert hi<prev
            prev = lo
            gap = min(value(select(set(range(len(vocab)))-set(row)))[0][0]-hi for row in rows)
            assert gap>0
            opt,omit = [],[]
            for row,((l,h),z) in zip(terms,vals):
                if l>hi:
                    continue
                assert eight.same(pair,z)
                opt.append(row)
                if p==1:
                    continue
                unguarded = bare(select(row))
                pad_limit = max(pad_limit,audit_graph(unguarded))
                bare_count += 1
                (l1,h1),z1,*_ = evaluate(unguarded,False)
                if eight.same(z1,pair):
                    omit.append(row)
                else:
                    assert l1>hi
            assert opt and (p==1 or opt==omit)
            old_cap = tuple(map(F,t["cap"]))
            old_opt = (t["solutions"] if k<8 else [a["indices"] for a in t["attain"]])
            if eight.same(pair,t["arms"]):
                assert old_cap[0]<=lo<=hi<=old_cap[1]
                delta = "same"
            else:
                assert hi<old_cap[0]
                delta = "smaller"
            changed = sorted(map(tuple,old_opt))!=opt
            levels.append(dict(budget=p,clauses=rows,candidates=len(terms),
                               margin=eight.G.q.decimal_bound(gap,40),arms=pair,
                               cap=eight.interval(lo,hi),relative=delta,solutions_changed=changed,
                               solutions=opt,without_eleven=omit))
        assert eight.same(pair,value(vocab)[1])
        result.append(dict(k=k,paths=vocab,levels=levels))
    assert count==504 and bare_count==244 and pad_limit==4
    return dict(checks=count,bare_checks=bare_count,max_pad=pad_limit,
                level_zero=eight.interval(base,high),arms=base_pair,cases=result)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print(json.dumps(main(),indent=2))
