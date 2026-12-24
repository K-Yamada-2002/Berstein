#!/usr/bin/env python3
"""Independently show ordinary shortest block graph recognizes the full selected return-trie
rather than only its subset. Extra multi-block moves and restrictions separately raw-audited."""
import json,sys
from pathlib import Path
from collections import defaultdict,deque
for path in sys.argv[1:]:
    data=json.load(open(path+'.json'));W=set(data['wordlist'])
    prefixes={w[:i] for w in W for i in range(len(w))}
    raw={}
    for p in prefixes:
        raw[p]={d:('' if p+d in W else p+d) for d in '123' if p+d in W or p+d in prefixes}
    assert all(raw.values())
    lines=Path(path).read_text().splitlines();n,Q=map(int,lines[0].split());states=[];i=1
    for j in range(n):
        name,*r,k=lines[i].split();i+=1
        E=[]
        for _ in range(int(k)):
            t,w,*M=lines[i].split();i+=1;E.append((int(t),w))
        states.append((name,E))
    assert i==len(lines)
    ordinary={i for i,(name,_) in enumerate(states) if name.endswith('_all')}
    # For every ordinary graph state and first digit, recover shortest ordinary
    # block from output edges -- not from generator's internal tables.
    first={}
    for i in ordinary:
        V=defaultdict(list)
        for j,w in states[i][1]:
            if j in ordinary and w!='~':V[w[0]].append((w,j))
        E={}
        for c,v in V.items():
            m=min(len(w) for w,j in v)
            E[c],=set((w,j) for w,j in v if len(w)==m)
        first[i]=E
    todo=deque([(0,'')]);seen=set(todo);checks=0
    while todo:
        i,p=todo.popleft()
        assert set(first[i])==set(raw[p]),(i,p,first[i],raw[p])
        for d,(w,j) in first[i].items():
            q=raw[p][d]
            if data['branch_only']:
                v=d;used=set()
                while len(raw[q])==1:
                    assert q not in used;used.add(q)
                    (c,q),=raw[q].items();v+=c
            else:v=d
            assert v==w
            checks+=1
            if (j,q) not in seen:seen.add((j,q));todo.append((j,q))
    assert {i for i,p in seen}==ordinary
    # Every original return word has a sequence of shortest ordinary block
    # moves ending at the root. This verifies no loss of the old IFS.
    for w in W:
        i=0;j=0
        while j<len(w):
            v,k=first[i][w[j]]
            assert w.startswith(v,j)
            i=k;j+=len(v)
        assert j==len(w) and i==0,(w,i)
    print(json.dumps({'graph':Path(path).name,'raw_return_words':len(W),
        'ordinary_states':len(ordinary),'reachable_rawprefix_pairs':len(seen),
        'shortest_block_checks':checks,'recognizes_entire_return_ifs':True},sort_keys=True))
