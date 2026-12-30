"""Exhaustive classification by longer-word conflicts and pressure tests."""
from collections import Counter
from hashlib import sha256
from nearest import F, forced, signed, accepts, initial, hull
from operator_cf import prove
import json

PLUS = {
    1: "D E",
    2: "AE DA DC ED EE",
    3: "AEB BED BEE CDA DCA DCC EDC",
    4: "AAEB ACDC BEED CBEE DCDA DEED EDCB",
    5: "BAAEB BEEDC CACDC CBEEB CBEEE CCBEE CEDCB DAAEB DCDAA DEEDC EACDC EBEED ECBEE",
    6: "ABAAEB ACBEEE ACEDCB BCBEEB BCEDCB CACDCC CBEEBA CCBEEA "
       "DCDAAB DCEDCB DEEDCE EACDCC ECBEEA EEBEED",
    7: "ABCBEEB ACACDCC ACBEEBA ACEDCBC BBCBEEB BCBEEBA BCBEEBC CBCEDCB CCCBEEA CDCCBEE "
       "CEACDCC CECBEEA DBCBEEB DCDAABE DCEDCBB DCEDCBE DEACDCC ECBEEAA ECCBEEA EEACDCC "
       "EEBEEDE EECBEEA",
}
MID={1:5474271611382,2:6171399018369,3:6401440729562,4:6478210644738,
     5:6502121549277,6:6507404183331,
     7:6508482313826}
T=10**13


def extra(n):
    return frozenset(PLUS[n].split())


def data(n):
    bans=forced(13)
    initial=frozenset(w for w in bans if len(w)<=n)
    blocks={frozenset(w[i:i+n] for i in range(len(w)-n+1)) for w in bans if len(w)>n}
    claims=[]
    for b in sorted(blocks,key=lambda b:(len(b),sorted(b))):
        if not any(x<=b for x in claims):
            claims.append(b)
    return initial,claims


def control(n,unresolved=None,progress=None,engine=None):
    start,blocks=data(n)
    big=frozenset(w for w in forced(13) if len(w)<=n+1)
    target=extra(n)
    assert all(len(s)==n for s in target)
    assert not start&target
    assert all(x&target for x in blocks)
    s=F(MID[n]-1,T)
    labels=Counter()
    witness=sha256()
    known={}
    def store(cut):
        if cut:
            known.setdefault(min(cut),[]).append(cut)
    widths={w:hull(w,False)[1]-hull(w,False)[0] for c in blocks for w in c}
    order={v:k for k,v in enumerate(sorted(set(widths.values())))}
    widths={w:order[z] for w,z in widths.items()}
    def assess(g,cut,k,l):
        h=prove(g,s,-1,k,l)
        if h is None:
            return False
        witness.update((json.dumps([sorted(cut),h],sort_keys=True)+"\n").encode())
        store(cut)
        labels[str(k)]+=1
        return True

    def visit(cut,keep,pending):
        labels["visited"]+=1
        assert not cut&keep
        if target<=cut:
            labels["subset"]+=1
            return
        for w in cut:
            if any(x<=cut for x in known.get(w,())):
                labels["earlier"]+=1
                return
        active=[x-keep for x in pending]
        if any(not x for x in active):
            labels["blocked"]+=1
            return
        if not active or min(map(len,active))>=2:
            g=signed(cut|big)
            if not g:
                labels["empty"]+=1
                return
            if not all(accepts(g,v) for v in keep):
                labels["reject"]+=1
                return
            if all(not accepts(g,v) for v in target-cut):
                labels["subset"]+=1
                return
            if engine is not None:
                if engine.query(g,s):
                    witness.update((json.dumps([sorted(cut),"normalized"])+"\n").encode())
                    store(cut)
                    labels["normalized"]+=1
                    return
            elif assess(g,cut,10,36):
                return
            if not active:
                if assess(g,cut,11,68) or assess(g,cut,15,129):
                    return
                if unresolved is None:
                    raise AssertionError((n,"unresolved",sorted(cut)))
                unresolved(cut|start)
                labels["unknown"]+=1
                return
        freq=Counter(w for v in active for w in v)
        choice=min(active,key=lambda x:(len(x)!=1,-min(widths[z] for z in x),
                                        len(x),-sum(freq[z] for z in x),sorted(x)))
        for w in sorted(choice,key=lambda x:(x not in target,-freq[x],x)):
            visit(cut|{w},keep,[d for d in pending if w not in d])
            keep=keep|{w}

    cut=frozenset()
    pending=blocks
    for w in sorted(target,key=lambda x:(-sum(len(u)==2 and x in u for u in blocks),-widths[x],x)):
        visit(cut,frozenset([w]),pending)
        cut=cut|{w}
        pending=[b for b in pending if w not in b]
        if progress:
            progress(n,w,labels)
    return dict(n=n,forced=len(start),clauses=len(blocks),visits=labels,
                upper_test=str(s),sha256=witness.hexdigest())

if __name__=="__main__":
    import sys
    initial()
    rows=[]
    for n in sorted(MID):
        engine=None
        if sys.argv[1:]:
            from fast import Server
            engine=Server(sys.argv[1],F(MID[n]-1,T))
        try:
            rows.append(control(n,engine=engine))
        finally:
            if engine:
                engine.finish()
    print(json.dumps(rows,indent=2,sort_keys=True))
