"""Independent finite-radius cap check: reconstruct final graph and all strikes."""
from fractions import Fraction as F
import json,sys
def lower(w):
    l,h=F(1,4),F(4,5)
    for d in reversed(w):
        l,h=1/(int(d)+h),1/(int(d)+l)
    return l
def check(r):
    t=F(r['point']); B=r['banned_words']
    certificates=[max(int(d)+lower(w[:i][::-1])+lower(w[i+1:])
                      for i,d in enumerate(w)) for w in B]
    assert min(certificates)>=F(r['next_bound'])>t
    S=sorted({''}|{b[:i] for b in B for i in range(1,len(b))})
    edges=set()
    for s in S:
      for a in '123':
        if not any((s+a).endswith(b) for b in B):
          edges.add((s,a,max((p for p in S if (s+a).endswith(p)),key=len)))
    # Simultaneously remove edges without predecessors or successors.
    while True:
        incoming={v for _,_,v in edges};outgoing={u for u,_,_ in edges}
        new={e for e in edges if e[0] in incoming and e[2] in outgoing}
        if new==edges:break
        edges=new
    V={s for e in edges for s in [e[0],e[2]]}
    assert len(V)==r['states']
    L={s:[] for s in V}; R={s:[] for s in V}
    for s,d,u in edges:R[s].append((int(d),u));L[u].append((int(d),s))
    x=y={s:(F(1,4),F(4,5)) for s in V}
    def advance(values,graph):
      return {s:(min(1/(d+values[v][1]) for d,v in graph[s]),
                 max(1/(d+values[v][0]) for d,v in graph[s])) for s in V}
    for k in range(1,161):
        x=advance(x,L);y=advance(y,R)
        cap=max(int(d)+x[s][1]+y[v][1] for s,d,v in edges)
        if cap<t:break
    assert cap<t
    # Corrupt one forbidden word: a single digit 2 has safe central height,
    # and assertion above must refuse it, not allow unsound certificates.
    assert max(F(2)+lower('')+lower(''),F(0))<t
    return dict(point=r['point'],states=len(V),edges=len(edges),bans=len(B),
                radius=k,cap=str(cap),min_strike=str(min(certificates)))
if __name__=='__main__':
  for line in open(sys.argv[1]):
    r=json.loads(line)
    if r['status']=='gap_M':print(json.dumps(check(r)),flush=True)
