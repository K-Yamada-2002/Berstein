"""The open interval omitted at any given cutoff, as two squared endpoints."""
from phase import *
from tree import cross, sweep


def first_sequence(label,arm):
    k = initial(label,arm)
    for i in range(3):
        yield k,convergent(arm,k),convergent(arm,k+12)
        k = next_mark(arm,k)


def start_at(label,pair):
    return max(convergent(arm,initial(label,arm))[1] for arm in pair)


def last(label,arm,Q):
    if label==PERIODIC:
        return convergent(arm,initial(label,arm))
    current = (0,0)
    for k,(a,b),(c,d) in first_sequence(label,arm):
        if b>Q:
            continue
        while d<=Q:
            a,b,c,d = c,d,5330*c-a,5330*d-b
        if b>current[1]:
            current = a,b
    assert current[1]>0
    return current


def squared(label,pair,Q):
    assert Q>=start_at(label,pair)
    return cross(3,*(last(label,arm,Q) for arm in pair),1 if label[1]=="L" else -1)


def exact(i,Q):
    if i not in range(1,5) or not isinstance(Q,int) or Q<1:
        raise ValueError("rank 1..4, positive integer order")
    pair = gap(i)
    labels = f"{i}L",f"{i}R"
    if Q>=max(start_at(*a) for a in zip(labels,pair)):
        return tuple(squared(*a,Q) for a in zip(labels,pair))
    values = sweep(i,Q)[2][-1][1]
    if len(values)==1:
        return None
    assert len(values)==2
    return values[0][1],values[1][0]


def changes(i,finish):
    labels = f"{i}L",f"{i}R"
    pairs = gap(i)
    a,b = map(bracket,pairs)
    first = [start_at(*a) for a in zip(labels,pairs)]
    n,m,values = sweep(i,finish)
    assert values[0]==(1,[(a[0]**2,b[1]**2)])
    assert values[1][0]==(15,108,202,169)[i-1]
    rows = []
    prevL,prevR = b[1]**2,a[0]**2
    for q,part in values[1:]:
        (l,L),(R,r) = part
        assert l==a[0]**2 and r==b[1]**2
        assert (L==F(103037,71**2) if i==1 else L>a[1]**2)
        assert L<R<b[0]**2
        assert L<=prevL and R>=prevR and (L,R)!=(prevL,prevR)
        prevL,prevR = L,R
        rows.append([q,str(L),str(R)])
    for j,(lab,pair,start) in enumerate(zip(labels,pairs,first)):
        # Test both sides of every possible jump in the overlap.
        order_set = {start,finish}|{q for q,_ in values if q>=start}
        if lab!=PERIODIC:
            for arm in pair:
                k = initial(lab,arm)
                while (q:=convergent(arm,k)[1])<=finish:
                    if q>=start:
                        order_set.add(q)
                    k = next_mark(arm,k)
        for q in sorted(order_set):
            _,parts = max((n,parts) for n,parts in values if n<=q)
            assert len(parts)==2 and parts[j][1-j]==squared(lab,pair,q)
    return dict(cutoffs=first,nodes=n,records=m,steps=rows)


def check():
    out = {}
    for i in range(1,5):
        finish = max(start_at(f"{i}{s}",p) for s,p in zip("LR",gap(i)))
        saved = changes(i,finish)
        longer = changes(i,finish*5330**2)
        assert longer["steps"][:len(saved["steps"])]==saved["steps"]
        saved["extra"] = [longer["nodes"],longer["records"],len(longer["steps"])]
        out[str(i)] = saved
    return out


if __name__=="__main__":
    if len(sys.argv)==2:
        n = int(sys.argv[1])
        for i in range(1,5):
            result = exact(i,n)
            if result:
                print(i,*(str(x) for x in result))
            else:
                print(i,"empty")
    else:
        print(json.dumps(check(),indent=2))
