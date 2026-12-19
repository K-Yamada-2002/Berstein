"""Finite checks for the word length, ban count and graph size at 41/10."""
from fractions import Fraction as F
import json

from escape import transitions, seams
from growth import growth
from projection import binary, chart_data, components, determinize


A = "122111112"
B = "221211111"
R = A[::-1]
Z = "122111221221"
U = "12"+A*4
J = F(5,19),F(19,24)


def read(edges,i,w):
    for d in w:
        if i<0:
            return -1
        i = edges[i][int(d)-1]
    return i


def emit(graph,initial,w):
    """Stop immediately after emitting w on the left, allowing right digits."""
    paths = [(i,w,"") for i in initial]
    result = set()
    while paths:
        i,u,v = paths.pop()
        if not u:
            result.add((i,v))
            continue
        for j,d,left in graph[i]:
            if not left:
                paths.append((j,u,v+d))
            elif d==u[0]:
                paths.append((j,u[1:],v))
    return result


def reversal(edges,main):
    active = frozenset(main)
    pairs = [(active,active)]
    seen = set(pairs)
    for forward,backward in pairs:
        for d in range(3):
            nxt = frozenset(edges[i][d] for i in forward if edges[i][d]>=0)
            prev = frozenset(i for i in active if edges[i][d] in backward)
            assert bool(nxt)==bool(prev), (forward,backward,d)
            pair = nxt,prev
            if nxt and pair not in seen:
                pairs.append(pair)
                seen.add(pair)
    return len(seen)


def interval(f,w):
    return sorted(f.app(f.Mat(w),x) for x in J)


def tail_gap(f,edges,end):
    pending = [(end,"")]
    below,above = [],[]
    for i,w in pending:
        a,b = interval(f,w)
        if b<F("0.3607"):
            below.append(b)
        elif a>F("0.3614"):
            above.append(a)
        else:
            assert len(w)<16
            pending.extend((j,w+str(d)) for d,j in enumerate(edges[i],1) if j>=0)
    return dict(tests=len(pending), below=str(max(below)), above=str(min(above)))


def markers(f,rules,chart,graph):
    states,_,_ = transitions(f,rules,chart)
    _,seeds = seams(f,chart)
    edges,roots = determinize(graph,with_roots=True)
    main = components(edges)[0]
    assert len(main)==144
    info = dict(reversal_pairs=reversal(edges,main))
    terminal = {read(edges,i,R*4) for i in main} - {-1}
    start = {read(edges,i,A*4) for i in main} - {-1}
    assert start=={59} and terminal=={6}
    i,j = 59,6
    assert i in main and j in main
    assert read(edges,i,A)==i and read(edges,j,R)==j
    assert read(edges,i,Z)==j and len(Z)%2==0

    # The accepted prefix need only reach one representative of state 59.
    compatible = [(k,u,v) for k,u,v in seeds if U.startswith(u)]
    assert len(compatible)==1
    k,u,v = compatible[0]
    assert read(edges,roots[k],U[len(u):])==i
    possibilities = emit(graph,[k],U[len(u):])
    assert possibilities
    for node,s in possibilities:
        assert (v+s).startswith("21"+B*2)
    info["entry"] = [k,u,v]
    info["other_prefixes"] = sorted({v+s for node,s in possibilities})
    info["end_states"] = [i,j]

    # At the last left digit the right word ends in at least 14 binary digits.
    endings = emit(graph,graph,R*4)
    assert endings and {t for t,s in endings}=={41}
    assert all(len(s)>=14 and set(s[-14:])<={"1","2"} for t,s in endings)
    info["minimum_other_suffix"] = min(len(s) for t,s in endings)
    T = states[41][2]
    assert T==(4,-8,-9,-7)
    info["terminal_map"] = list(T)
    info["gap"] = tail_gap(f,edges,j)

    # The actual continuation z at the inner arm, then the one z* that
    # would give equality with the modified opposite continuation y.
    z = interval(f,"21321"+B*2)
    y = interval(f,"111322")
    inv = f.inv(T)
    assert all(inv[2]*t+inv[3] != 0 for t in y)
    assert (inv[2]*y[0]+inv[3])*(inv[2]*y[1]+inv[3])>0
    exact = sorted(f.app(inv,t) for t in y)
    assert F(".3607") < z[0] < z[1] < F(".3609")
    assert F(".3611") < exact[0] < exact[1] < F(".3613")
    upper = 3+interval(f,"111")[1]+interval(f,"22")[1]
    assert upper<F("4.099131")
    info.update(actual=list(map(str,z)), threshold=list(map(str,exact)),
                new_three_upper=str(upper))
    return info


def main():
    f,rules,chart,graph,_ = chart_data()
    binary()
    assert len(U)%2==0 and len(R*4)%2==0
    return dict(growth=growth(f,graph), markers=markers(f,rules,chart,graph))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print(json.dumps(main(),indent=2))
