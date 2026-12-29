"""Prove exhaustiveness by witnessed conflicts and upper pressure bounds."""
from models import (poly, F, Q, BELOW, Counter, bad, graph, paths, admits,
                    choice, forced, reverse, shrink, json, sha256)

LIMITS = {1:"0.53",2:"0.57",3:"0.63",4:"0.644",5:"0.6491",6:"0.6491",
          7:"0.65027",8:"0.65045",9:"0.6507758","S":"0.6507633"}
TASKS = {str(i):(i,i,Q,False) for i in range(1,10)}
TASKS.update(S=(9,"S",Q,True),lower=(9,"S",BELOW,False))


def block(w,n):
    assert len(w)>n
    return frozenset(w[i:i+n] for i in range(len(w)-n+1))


def clauses(n,t):
    raw = {block(w,n) for w in bad(t) if len(w)>n}
    rows = []
    for r in sorted(raw,key=lambda r:(len(r),sorted(r))):
        if not any(u<=r for u in rows):
            rows.append(r)
    return rows


def conflict(rows,n,t):
    p = max(paths(rows))
    if p[0]<=t:
        return None
    a,b,d,u,v = p
    assert d==3
    w = min(shrink(u,v,t),key=lambda z:(len(z),z))
    assert admits(rows,w)
    return w


def proof(tag):
    n,key,t,sym = TASKS[tag]
    start = forced(n,t)
    answer = choice(key,t)
    wins = [answer]
    if answer!=reverse(answer):
        wins.append(reverse(answer))
    s = F(LIMITS[key])
    initial = clauses(n,t)
    stats,skipped = Counter(),[]
    visited = sha256()

    def record(z):
        visited.update(json.dumps(z,separators=(",",":"),sort_keys=True).encode()+b"\n")

    def small(bans,rows,m,rounds):
        # Failure to prove an upper bound does not remove this branch.
        try:
            data = poly.test(rows,s,-1,m,rounds)
        except AssertionError:
            return False
        stats["small_"+str(m)] += 1
        record((sorted(bans),data))
        skipped.append(bans)
        if bans!=reverse(bans):
            skipped.append(reverse(bans))
        return True

    def visit(cut,keep,pending):
        stats["nodes"] += 1
        assert not (cut&keep)
        assert not sym or (cut==reverse(cut) and keep==reverse(keep))
        if any(u<=cut for u in skipped):
            stats["previous"] += 1
            return
        missing = [v-start-cut for v in wins]
        if any(not words for words in missing):
            stats["covered"] += 1
            return
        active = [r-keep for r in pending]
        if any(not r for r in active):
            stats["blocked"] += 1
            return
        if not active or min(map(len,active))>1:
            rows = graph(start|cut)
            if not rows:
                stats["empty"] += 1
                return
            if any(all(not admits(rows,x) for x in words) for words in missing):
                stats["covered"] += 1
                return
            if small(cut,rows,11,55):
                return
            if not active:
                if small(cut,rows,16,115):
                    return
                w = conflict(rows,n,t)
                assert w is not None, ("unclassified",tag,sorted(cut))
                c = block(w,n)
                assert not c&cut
                record(w)
                stats["further"] += 1
                pending = [c]
                active = [c-keep]
                if not active[0]:
                    stats["blocked"] += 1
                    return
        freq = Counter(x for r in active for x in r)
        c = min(active,key=lambda r:(len(r),-sum(freq[x] for x in r),sorted(r)))
        for x in sorted(c,key=lambda x:(-freq[x],x)):
            if x in keep:
                continue
            add = frozenset((x,x[::-1])) if sym else frozenset((x,))
            visit(cut|add,keep,[r for r in pending if not r&add])
            keep = keep|add

    assert start==reverse(start)
    visit(frozenset(),frozenset(),initial)
    return dict(threshold=str(s),height=str(t),symmetric=sym,forced=len(start),
                initial=len(initial),counts=dict(stats),sha256=visited.hexdigest())


if __name__=="__main__":
    import sys
    for tag in sys.argv[1:] or TASKS:
        print(tag,json.dumps(proof(tag)),flush=True)
