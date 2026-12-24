#!/usr/bin/env python3
"""Independent rational + unminimized raw-language audit of a block/prefix graph.

Does not call trie_chart.py. A successful audit certifies that paths from the
all-2 root are legal Short13 paths, and that every rational hull / past-shape
interval is invariant under every allowed move. No projected interval claim.
"""
import sys,json
from pathlib import Path
from fractions import Fraction as F
from collections import deque
def matrix(w):
    a,b,c,d=1,0,0,1
    for v in map(int,w):
        a,b,c,d=b,a+v*b,d,c+v*d
    return a,b,c,d
def evalm(M,x):
    a,b,c,d=M
    assert c*x+d>0
    return (a*x+b)/(c*x+d)
def main():
    source,graph=sys.argv[1:3]
    bans=json.loads(Path(source).read_text())['bans']
    assert all('3' in w for w in bans) and set(bans)==set(w[::-1] for w in bans)
    prefix={""}|{w[:k] for w in bans for k in range(1,len(w))}
    def step(s,digit):
        v=s+digit
        if any(v.endswith(w) for w in bans):return None
        return max((w for w in prefix if v.endswith(w)),key=len)
    def read(s,w):
        if w=='~':return s
        for d in w:
            s=step(s,d)
            if s is None:return None
        return s
    lines=Path(graph).read_text().splitlines()
    n,Q=map(int,lines[0].split());k=1;S=[];root=None
    for i in range(n):
        name,a,b,u,v,m=lines[k].split();k+=1
        a,b,u,v=(F(int(z),Q) for z in (a,b,u,v))
        assert 0<a<b<1 and 0<=u<v<=1
        E=[]
        for _ in range(int(m)):
            j,w,*M=lines[k].split();k+=1
            j=int(j);M=tuple(map(int,M))
            assert 0<=j<n and (w=='~' or (w and set(w)<={'1','2','3'}))
            assert M==matrix('' if w=='~' else w)
            E.append((j,w,M))
        assert E # no dead state
        S.append((name,(a,b,u,v),E))
    assert k==len(lines)
    # Initial state root specifically represents all-2 past, with strict enclosure.
    assert S[0][0]=='0_all';i=0;_,box,_=S[0]
    assert (1+box[2])**2<2<(1+box[3])**2
    # Check no cycle of zero-digit restrictions anywhere. Since all marked moves
    # go ordinary->partial and there are no marks from a partial state, this
    # also ensures total prefix length grows on an infinite move path.
    for i,(name,B,E) in enumerate(S):
        for j,w,M in E:
            if w=='~':assert name.endswith('_all') and not S[j][0].endswith('_all')
            C=S[j][1]
            a,b,c,d=M
            assert all(B[0]<=evalm(M,x)<=B[1] for x in C[:2])
            assert all(C[2]<=evalm((a,c,b,d),x)<=C[3] for x in B[2:])
    # Enumerate raw contexts directly from forbidden words (no minimized chart).
    start=read("",'2'*20);assert start is not None
    seen={(0,start)};todo=deque(seen);checks=0
    while todo:
        i,s=todo.popleft()
        for j,w,M in S[i][2]:
            p=read(s,w);assert p is not None,(i,s,w)
            checks+=1
            if (j,p) not in seen:seen.add((j,p));todo.append((j,p))
    assert {i for i,s in seen}==set(range(n)), ('unreachable',n,len({i for i,s in seen}))
    # A cycle root digit2 returns root. Useful to ensure periodic all2 past path.
    assert any(j==0 and w=='2' for j,w,m in S[0][2])
    print(json.dumps({'graph':Path(graph).name,'states':n,'edges':sum(len(E) for _,_,E in S),
                      'raw_context_pairs':len(seen),'raw_path_checks':checks,'invariant_bounds':True,
                      'zero_digit_acyclic':True,'strict_realizable_root_shape':True},sort_keys=True))
if __name__=='__main__':main()
