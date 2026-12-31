"""Literal forbidden-word and rooted-product audit of the exact six-context
H2 guard. This is diagnostic only; central cover is not established."""
from collections import deque,defaultdict
from pathlib import Path
import json
x=json.loads(Path('pair-literal.json').read_text())
A=x['edges'];bans=x['bans'];orig=x['rules'];N=len(A)
def rec(dest,s,fun):
    st=set(fun)-{-1}
    if dest not in st:return
    if st=={dest}:yield s;return
    assert len(s)<12
    for d in range(3):
        f=tuple(-1 if A[i][d]<0 else fun[A[i][d]]for i in range(N))
        yield from rec(dest,str(d+1)+s,f)
def language(rules):
    trig=defaultdict(set)
    for sources,before,core,ends in rules:
        for i in sources:
            for end in ends.split(','):trig[i].add(before+core+end)
    extra=sorted({s+w for i,ws in trig.items()for w in ws for s in rec(i,'',tuple(range(N)))})
    def transition(v,d):
        i,p=v;j=A[i][d-1]
        if j<0:return None
        z=tuple(sorted({s[1:]for s in set(p)|trig[i]if s[0]==str(d)}))
        return None if '' in z else (j,z)
    words=bans+extra
    prefixes=sorted({w[:i]for w in words for i in range(len(w))},key=lambda s:(-len(s),s))
    def step(s,d):
        t=s+str(d)
        if any(t.endswith(w)for w in words):return None
        return next(w for w in prefixes if t.endswith(w))
    def read(w):
        s=''
        for d in w:s=step(s,d);assert s is not None
        return s
    roots=[(1,()),(32,())];init=list(zip(roots,[read('111111'),read('1231')]))
    seen=set(init);q=deque(init);edges=0
    while q:
        a,b=q.popleft()
        for d in (1,2,3):
            i,j=transition(a,d),step(b,d)
            assert (i is None)==(j is None)
            if i is None:continue
            edges+=1
            if (i,j)not in seen:seen.add((i,j));q.append((i,j))
    assert len(seen)>0
    # Check every live monitor vertex can be padded to the all-2 loop.
    V={a for a,b in seen};dest=[]
    for v in V:
        u=transition(v,2)
        if u==v:dest.append(v)
    assert dest
    good=set(dest);distance=0
    while good!=V:
        new=good|{v for v in V if any(transition(v,d)in good for d in (1,2,3))}
        assert new!=good
        good=new;distance+=1
    return extra,transition,roots,dict(product_vertices=len(seen),product_edges=edges,monitor_vertices=len(V),monitor_edges=sum(transition(v,d)is not None for v in V for d in (1,2,3)),padding_distance=distance)
full,old,roots,stats=language(orig);assert full==x['extra'] and [stats['product_vertices'],stats['product_edges']]==x['root_product']
out=[]
for drop in ([30],[31],[30,31]):
    rules=[[list(i)if isinstance(i,list)else i for i in r]for r in orig]
    rules[0][0]=[i for i in rules[0][0]if i not in drop]
    extra,new,roots2,result=language(rules);assert roots2==roots and set(extra)<set(full)
    # Full language included in reduced; find shortest extra permitted prefix per root.
    witnesses=[]
    for root in roots:
        q=deque([(root,root,'')]);seen={(root,root)};witness=None
        while q:
            p,qv,w=q.popleft()
            for d in (1,2,3):
                a,b=old(p,d),new(qv,d);s=w+str(d)
                assert not(a is not None and b is None)
                if a is None and b is not None and witness is None:witness=s
                if a is not None and (a,b)not in seen:
                    seen.add((a,b));q.append((a,b,s))
        witnesses.append({'root':root[0],'shortest_extra_permitted_prefix':witness,'comparison_states':len(seen)})
    out.append(dict(omitted_sources=drop,removed_words=sorted(set(full)-set(extra)),extra=extra,witnesses=witnesses,**result))
print(json.dumps(dict(full=stats,variants=out,scope='literal language and guard only; no new central cover'),indent=2))
