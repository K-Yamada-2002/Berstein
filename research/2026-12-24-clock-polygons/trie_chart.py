#!/usr/bin/env python3
# Input: finite prefix-free return alphabet, all of whose words return to common Short13 hub.
# Deterministic proper-prefix quotient; optional fixed suffix memory, block jumps,
# minimum future-state hull constraints, and 12/23 next-digit restrictions.
import argparse
from fractions import Fraction as F
from pathlib import Path
from collections import deque
import json
def mm(x,y):
    a,b,c,d=x;e,f,g,h=y
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def fd(x,d):
    return F(1,d+x)
def ev(m,x):
    a,b,c,d=m
    return (a*x+b)/(c*x+d)
def transpose(m):
    a,b,c,d=m
    return a,c,b,d
I=(1,0,0,1)
def mat(w):
    m=I
    for d in w:m=mm(m,(0,1,1,int(d)))
    return m
def bounds(t,Q):
    return F((min(t)*Q).__floor__(),Q),F((max(t)*Q).__ceil__(),Q)
def main():
    a=argparse.ArgumentParser()
    a.add_argument('loops')
    a.add_argument('output')
    a.add_argument('--n',type=int,default=18)
    a.add_argument('--memory',type=int,default=0)
    a.add_argument('--no-minimize',action='store_true')
    a.add_argument('--shape-cap',default=None)
    a.add_argument('--depth',type=int,default=2)
    a.add_argument('--partial',action='store_true')
    a.add_argument('--branch-only',action='store_true')
    a.add_argument('--block-cap',default=None)
    a.add_argument('--merge-partials',default=None)
    a.add_argument('--digit-limit',type=int,default=12)
    ar=a.parse_args()
    ls=Path(ar.loops).read_text().splitlines()
    Q,l,h,N=map(int,ls[0].split());base=(F(l,Q),F(h,Q))
    words=[(w,tuple(map(int,m))) for w,*m in [x.split() for x in ls[1:]]];assert ar.n<=N==len(words)
    words=sorted(words,key=lambda e:e[1][2]*base[1]+e[1][3])[:ar.n]
    W={w for w,m in words};assert len(W)==ar.n and "2" in W
    assert all(m==mat(w) for w,m in words)
    assert not any(w[:j] in W for w in W for j in range(1,len(w)))
    proper=sorted({w[:j] for w in W for j in range(len(w))})
    raw={}
    for s in proper:
        raw[s]=tuple('' if s+str(d) in W else s+str(d) if s+str(d) in proper else None for d in range(1,4))
    # Quotient deterministic future-language graphs by partition refinement.
    p={s:0 for s in proper}
    while True:
        look={};np={s:look.setdefault(tuple(-1 if a is None else p[a] for a in raw[s]),len(look)) for s in proper}
        if p==np:break
        p=np
    if ar.no_minimize:p={s:i for i,s in enumerate(proper)}
    if ar.shape_cap:
        assert not ar.no_minimize and ar.memory==0
        cap=F(ar.shape_cap)
        # Derive exact invariant past boxes in the raw clock before quotienting.
        P0={u:(F(0),F(1)) for u in proper}
        for _ in range(48):
            V={u:[] for u in proper}
            for u,row in raw.items():
                for d,v in enumerate(row,1):
                    if v is not None:V[v]+=[fd(x,d) for x in P0[u]]
            P0={u:bounds(v,Q) for u,v in V.items()}
        for u,row in raw.items():
            for d,v in enumerate(row,1):
                if v is not None:assert P0[v][0]<=fd(P0[u][1],d)<fd(P0[u][0],d)<=P0[v][1]
        # Future-equivalent classes are split into greedy shape-compatible clusters,
        # with root separate. Never merge a pair if the joined raw hull exceeds cap.
        new={'':0};k=1
        for typ in sorted(set(p.values())):
            parts=sorted((u for u in proper if u and p[u]==typ),key=lambda u:P0[u])
            left=None;right=None
            for u in parts:
                a,b=P0[u]
                if left is None or max(right,b)-left>cap:
                    left,right=a,b;k+=1
                else:right=max(right,b)
                new[u]=k
        p=new
        # Congruence refinement propagates shape splits through predecessor classes.
        while True:
            look={};np={u:look.setdefault((p[u],tuple(-1 if v is None else p[v] for v in raw[u])),len(look)) for u in proper}
            equivalent=all((p[u]==p[v])==(np[u]==np[v]) for u in proper for v in proper)
            p=np
            if equivalent:break
    G={}
    for s in proper:
        row=tuple(-1 if a is None else p[a] for a in raw[s])
        assert G.setdefault(p[s],row)==row
    root=(p[''],'2'*ar.memory)
    states=[];idx={root:0};todo=deque([root]);edges=[]
    while todo:
        i,s=todo.popleft()
        states.append((i,s));out=[]
        for d,j in enumerate(G[i],1):
            if j<0:out.append(-1);continue
            x=(j,(s+str(d))[-ar.memory:] if ar.memory else '')
            if x not in idx:idx[x]=len(idx);todo.append(x)
            out.append(idx[x])
        edges.append(tuple(out))
    assert len(idx)==len(states)
    n=len(states)
    # Forward tail hull in each node; at transitions F_d(I_j) subset I_i.
    B=[(F(1,4),F(4,5))]*n
    P=[(F(0),F(1))]*n
    for k in range(48):
        newB=[]
        for row in edges:
            vals=[fd(x,d) for d,j in enumerate(row,1) if j>=0 for x in B[j]]
            newB.append(bounds(vals,Q))
        vals=[[] for _ in states]
        for i,row in enumerate(edges):
            for d,j in enumerate(row,1):
                if j>=0:vals[j]+=[fd(x,d) for x in P[i]]
        newP=[bounds(v,Q) for v in vals]
        for i in range(n):
            assert B[i][0]<=newB[i][0]<newB[i][1]<=B[i][1]
            assert P[i][0]<=newP[i][0]<newP[i][1]<=P[i][1]
        B,P=newB,newP
    for i,row in enumerate(edges):
        for d,j in enumerate(row,1):
            if j>=0:
                assert B[i][0]<=fd(B[j][1],d)<fd(B[j][0],d)<=B[i][1]
                assert P[j][0]<=fd(P[i][1],d)<fd(P[i][0],d)<=P[j][1]
    # Truncated composition: all 1..depth legal digit words,
    # plus optional 2-of-3 restriction on immediate successor digits,
    # always in a distinct layer. Restriction state must consume next digit.
    # Compress forced (single-continuation) digit stretches, keeping branching
    # states and their already-checked original hulls and shape intervals.
    # Every one-digit transition is first available in the raw trie. A block
    # ends at the next branch; no infinite deterministic cycle is permitted.
    if ar.branch_only:
        keep=[i for i,row in enumerate(edges) if sum(t>=0 for t in row)>1]
        K={i:j for j,i in enumerate(keep)}
        assert keep[0]==0
    else:
        keep=list(range(n));K={i:i for i in keep}
    base_edges=[]
    for i in keep:
        out=[]
        for d,j in enumerate(edges[i],1):
            if j<0:continue
            w=str(d);seen=set()
            while j not in K:
                assert j not in seen;seen.add(j)
                (d,j),= [(d,j) for d,j in enumerate(edges[j],1) if j>=0]
                w+=str(d)
            out.append((K[j],w))
        assert out;base_edges.append(out)
    B=[B[i] for i in keep];P=[P[i] for i in keep]
    n0=n;n=len(keep)
    branch_classes=[[i] for i in range(n)]
    if ar.block_cap:
        assert ar.branch_only and ar.no_minimize and not ar.shape_cap and ar.memory==0
        cap=F(ar.block_cap)
        # First identify equivalent block-labelled future languages.
        labels=[0]*n
        while True:
            L={};V=[L.setdefault(tuple((w,labels[j]) for j,w in E),len(L)) for E in base_edges]
            if V==labels:break
            labels=V
        # Preserve realized shape hulls at branch boundaries only; intermediate
        # forced digits no longer require separate invariant boxes. Root separate.
        C={0:0};k=0
        for typ in sorted(set(labels)):
            items=sorted((i for i in range(1,n) if labels[i]==typ),key=lambda i:P[i])
            lo=None;hi=None
            for i in items:
                a,b=P[i]
                if lo is None or max(hi,b)-lo>cap:lo,hi=a,b;k+=1
                else:hi=max(hi,b)
                C[i]=k
        labels=[C[i] for i in range(n)]
        while True:
            L={};V=[L.setdefault((labels[i],tuple((w,labels[j]) for j,w in E)),len(L)) for i,E in enumerate(base_edges)]
            if all((labels[i]==labels[j])==(V[i]==V[j]) for i in range(n) for j in range(n)):
                labels=V;break
            labels=V
        branch_classes=[[] for _ in set(labels)]
        for i,l in enumerate(labels):branch_classes[l].append(i)
        assert branch_classes[0]==[0]
        newE=[];newB=[];newP=[];newkeep=[]
        for members in branch_classes:
            E=tuple((labels[j],w) for j,w in base_edges[members[0]])
            assert all(tuple((labels[j],w) for j,w in base_edges[i])==E for i in members)
            newE.append(list(E));newkeep.append(keep[members[0]])
            newB.append((min(B[i][0] for i in members),max(B[i][1] for i in members)))
            newP.append((min(P[i][0] for i in members),max(P[i][1] for i in members)))
        base_edges,B,P,keep=newE,newB,newP,newkeep;n=len(keep)
    children={i:[(i,'all',base_edges[i])] for i in range(n)}
    groups=[(i,'all',row) for i,row in enumerate(base_edges)]
    BB=B.copy();PP=P.copy()
    partialLookup={}
    if ar.partial:
        for i,row in enumerate(base_edges):
            if len(row)!=3:continue
            for name in ['12','23']:
                t=[(j,w) for j,w in row if w[0] in name]
                assert len(t)==2
                box=bounds([ev(mat(w),x) for j,w in t for x in B[j]],Q)
                k=None
                if ar.merge_partials:
                    cap=F(ar.merge_partials)
                    key=(name,tuple(t))
                    for j in partialLookup.get(key,[]):
                        lo,hi=min(PP[j][0],P[i][0]),max(PP[j][1],P[i][1])
                        if hi-lo<=cap:
                            assert box==BB[j];PP[j]=(lo,hi);k=j;break
                if k is None:
                    k=len(groups);groups.append((i,name,t));BB.append(box);PP.append(P[i])
                    if ar.merge_partials:partialLookup.setdefault(key,[]).append(k)
                children[i].append((k,name,t))
    def traverse(row,w='',count=0):
        for j,v in row:
            W=w+v
            if count and len(W)>ar.digit_limit:continue
            yield j,W
            if count+1<ar.depth:yield from traverse(base_edges[j],W,count+1)
    E=[]
    for i,(src,name,row) in enumerate(groups):
        new=[]
        if name=='all':
            for t,nm,rr in children[src][1:]:new.append((t,'~',I))
        for j,w in traverse(row):
            for t,nm,rr in children[j]:new.append((t,w,mat(w)))
        assert all(BB[i][0]<=ev(m,x)<=BB[i][1] and PP[j][0]<=ev(transpose(m),r)<=PP[j][1] for j,w,m in new for x in BB[j] for r in PP[i])
        new.sort(key=lambda t:min(ev(t[2],x) for x in BB[t[0]]))
        E.append(new)
    with open(ar.output,'w') as f:
        print(len(groups),Q,file=f)
        for i,(src,name,row) in enumerate(groups):
            print(str(src)+'_'+name,*[int(x*Q) for x in (*BB[i],*PP[i])],len(E[i]),file=f)
            for j,w,m in E[i]:print(j,w,*m,file=f)
    # Print certificate fixed graph + exact integer bounds + witness quotient.
    j={'Nwords':len(words),'rawprefix':len(proper),'quotient':len(G),'states':n,'groups':len(groups),
      'edges':edges,'base_edges':base_edges,'kept_indices':keep,'precompression_states':n0,'root':0,'state_labels':[states[i] for i in keep],'quotient_labels':p,
      'tail':[[int(x*Q) for x in z] for z in B],'past':[[int(x*Q) for x in z] for z in P],'unit':Q,
      'wordlist':sorted(W),'max_edges':max(map(len,E)),'total_edges':sum(map(len,E)),'depth':ar.depth,
      'partial':ar.partial,'memory':ar.memory,'shape_cap':ar.shape_cap,'no_minimize':ar.no_minimize,'branch_only':ar.branch_only,'digit_limit':ar.digit_limit,'block_cap':ar.block_cap,'merge_partials':ar.merge_partials,'branch_classes':branch_classes}
    Path(ar.output+'.json').write_text(json.dumps(j,sort_keys=True,indent=2)+'\n')
    print({k:v for k,v in j.items() if k in ['Nwords','rawprefix','quotient','states','groups','max_edges','total_edges','depth','partial','memory']})
if __name__=='__main__':main()
