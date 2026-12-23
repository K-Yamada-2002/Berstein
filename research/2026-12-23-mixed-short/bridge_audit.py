"""Second exact audit, with a simple analytic bound for all shapes r in [0,1]."""
from independent import raw,A,B,outer
from fractions import Fraction as F
import json

def audit(bans):
    graph=raw(bans)
    hub='2'*(max(map(len,bans))-1)
    assert hub in graph
    # Every possible bi-infinite past suffix reaches the hub.
    reached={hub}
    while True:
        nxt=reached|{u for u,row in graph.items() if set(row.values()) & reached}
        if nxt==reached: break
        reached=nxt
    assert len(reached)==len(graph)
    def state(word):
        t=hub
        for d in word:t=graph[t][d]
        return t
    # Greedy exact outer hull based on disjoint CF digit intervals.
    # Whole word prefix parity must be included when choosing extremal digits.
    def extremal(word,maximize):
        t=state(word);tail=''
        for i in range(44):
            # CF increasing in an EVEN numbered digit, decreasing in odd.
            want_max_digit=maximize == ((len(word)+i+1)%2==0)
            d=(max if want_max_digit else min)(graph[t])
            tail+=d;t=graph[t][d]
        return outer(word+tail)
    assert '2' in graph[state('331')] and '3' in graph[state('331')]
    assert '2' in graph[hub] and '3' in graph[hub]
    a,b,c,d=extremal('3312',True),extremal('3313',False),extremal('3',True),extremal('2',False)
    assert a[1]<b[0]<b[1]<c[0]<=c[1]<d[0]
    # p_r=(identity)/(1+r*x). For endpoints a<b<c<d:
    # width(g)/width(h) <= ratio at r=1 (all factors monotone);
    # bridge/g <= ratio at r=0 (common b cancels, ratio decreases in r).
    gap_over_other=(b[1]-a[0])*(1+c[1])*(1+d[1])/((d[0]-c[1])*(1+a[0])*(1+b[0]))
    bridge_over_gap=(c[1]-b[0])/(b[0]-a[1])
    assert gap_over_other < F("0.004")
    assert bridge_over_gap < F("0.072")
    return {'states':len(graph),'all_reach_hub':True,
        'endpoints':[[str(t) for t in z] for z in (a,b,c,d)],
        'max_gap_ratio':str(gap_over_other),'max_gap_ratio_float':float(gap_over_other),
        'max_bridge_ratio':str(bridge_over_gap),'max_bridge_ratio_float':float(bridge_over_gap)}
if __name__=='__main__':
    print(json.dumps({'A':audit(A),'B':audit(B)},indent=2))
