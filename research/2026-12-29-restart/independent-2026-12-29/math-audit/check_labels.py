"""Compare old suffix signature construction with standalone repeat_check matches."""
from collections import defaultdict,Counter
from pathlib import Path
import sys,json
repo=Path(sys.argv[1]);chart=Path(sys.argv[2]).read_text().splitlines()
sys.path.insert(0,str(repo/'research/2026-12-29-restart'))
import post
N,W,D,T,Q=map(int,chart[0].split())
A=[list(map(int,x.split()[:3])) for x in chart[1:N+1]]
part=list(map(int,chart[N+2].split()))
rr=post.old.SIMPLE
by_prefix=defaultdict(list);keys=set();all_key=(99,'')
def key(j,k):
    src,a,w,b=rr[j]
    if not a and not k:return all_key
    return (-1-j if a else src[0],w[:k])
for j,(src,a,w,b) in enumerate(rr):
    for k in range(7):
        assert len(w)>k
        by_prefix[w[:k]].append((j,k));keys.add(key(j,k))
hands=0;matched=0;checked=0;counts=Counter()
def visit(src,i,w,states):
    global hands,matched,checked
    hands+=1
    label={all_key}
    for h in range(len(w)):
        t=states[h]
        k=(t,w[h:])
        if h and k in keys:label.add(k)
        for j,(s,a,_,_) in enumerate(rr):
            if a!=w[h]:continue
            if not any(t==o or part[o]==t for o in s):continue
            k=(-1-j,w[h+1:])
            if k in keys:label.add(k)
    # This independently tests all relevant literal suffix matches.
    # Nonmatching suffixes must be rejected in repeat_check::matches
    # (except the always-true unactivated count-zero signature).
    want={all_key}
    for k in range(min(6,len(w)-1)+1):
        for j,k0 in by_prefix[w[len(w)-k:]]:
            assert k==k0
            origins,a,_,_=rr[j];head=len(w)-k
            if not a:
                yes=not k or states[head]==origins[0]
            else:
                t=states[head-1]
                yes=w[head-1]==a and any(t==o or part[o]==t for o in origins)
            if yes:
                want.add(key(j,k));matched+=1
            checked+=1
    assert label==want,(src,w,label,want)
    counts[len(w)]+=1
    if len(w)==8:return
    for d,j in enumerate(A[i],1):
        if j>=0:visit(src,j,w+str(d),states+[j])
for i in range(N):visit(i,i,'',[i])
print(json.dumps(dict(hands=hands,hand_lengths=counts,all_possible_flags=hands*len(rr)*7,
                      literal_suffix_cases_checked=checked,matched_suffix_cases=matched,signature_keys=len(keys)),indent=2))
