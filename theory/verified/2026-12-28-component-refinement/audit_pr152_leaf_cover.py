#!/usr/bin/env python3
"""Check independent prune leaf parameter coverage without trusting subdivision.

Leaves cover all possible chronological suffixes p (read as reversed-prefix
trie) and all thresholds in the indicated closed dyadic interval. At a trie
node, union its associated threshold intervals with all ancestors' intervals.
If that does not cover the whole threshold range, every next older digit
must exist in the suffix trie. Recursion proves coverage of every possible
past up to the maximum checked suffix length. This tests no-cost or numerical
claims beyond each leaf's recorded strict bound.
"""
import json,sys
from pathlib import Path
from collections import defaultdict
def merge(v):
    out=[]
    for a,b in sorted(v):
        if out and a<=out[-1][1]:
            out[-1]=(out[-1][0],max(out[-1][1],b))
        else:out.append((a,b))
    return out
def run(path):
    o=json.loads(Path(path).read_text());r=o['summary'];N=o['N'];Q=o['Q'];x=r['alphabet']
    low=r['lower']*N//100000;hi=-(-r['upper']*N//100000)
    leaves=o['leaves'];assert len(leaves)==r['leaf_count']
    assert max(t[4]for t in leaves)==r['maxweight']<Q
    assert max(len(t[0])for t in leaves)==r['maxpast']<=11
    buckets=defaultdict(list);prefixes={()};C=0
    for p,a,b,z,w,L in leaves:
        assert all(1<=d<=x for d in p) and low<=a<b<=hi
        assert 0<=w<Q and 0<=L<=(10 if x==3 else 7) and 0<=z<=32
        t=tuple(reversed(p));buckets[t].append((a,b))
        prefixes.update(t[:i]for i in range(1,len(t)+1))
    def cover(t,v):
        nonlocal C
        C+=1
        v=merge(v+buckets[t])
        if v==[(low,hi)]:return
        assert len(t)<11 and all(t+(k,)in prefixes for k in range(1,x+1)),(path,t,v)
        for k in range(1,x+1):cover(t+(k,),v)
    cover((),[])
    return dict(file=Path(path).name,leaf_count=len(leaves),trie_checked=C,max_bound=r['maxweight'],Q=Q)
if __name__=='__main__':print(json.dumps([run(p)for p in sys.argv[1:]],indent=2))
