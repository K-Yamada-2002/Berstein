"""Independent explicit block automata and directed integer height envelopes.
Read only declared bans/expectations, no imports from owner checkers.
"""
from collections import deque,defaultdict
from itertools import product
from fractions import Fraction
import json,pathlib,hashlib,time
D=pathlib.Path(__file__).resolve().parents[1]
W=json.load(open(D/"winners.json"))
O=json.load(open(D/"outer.json"))
S=10**36

def trim(g):
    rev=defaultdict(set)
    for i,a in enumerate(g):
        for j in a:
            if j>=0: rev[j].add(i)
    inc=[len(rev[i]) for i in range(len(g))]
    out=[len(set(r)-{-1}) for r in g]
    live=set(range(len(g))); q=deque(i for i in live if min(inc[i],out[i])==0)
    while q:
        i=q.popleft()
        if i not in live: continue
        live.remove(i)
        for j in set(g[i])&live:
            inc[j]-=1
            if not inc[j]: q.append(j)
        for j in rev[i]&live:
            out[j]-=1
            if not out[j]: q.append(j)
    ids={i:j for j,i in enumerate(sorted(live))}
    return [tuple(ids.get(j,-1) for j in g[i]) for i in sorted(live)]

def minimize(g):
    # Refinement using each letter's inverse of a block. Independent of
    # the owner's ordered transition signature iteration.
    partition=[set(range(len(g))),{-1}]
    allids=set(range(len(g)))|{-1}; q=deque(partition[:])
    while q:
        block=q.popleft()
        for c in range(len(g[0])):
            pre={i for i in allids if (-1 if i<0 else g[i][c]) in block}
            new=[]
            for p in partition:
                a,b=p&pre,p-pre
                if a and b:
                    new.extend([a,b])
                    q.extend([a,b])
                else: new.append(p)
            partition=new
    p=[x for x in partition if -1 not in x]
    ids={i:j for j,x in enumerate(p) for i in x}
    return [tuple(ids.get(k,-1) for k in g[min(x)]) for x in p]

def blockgraph(bans, alphabet):
    n=max(map(len,bans)); bad=set(bans)
    level={""}
    for k in range(n-1):
        level={w+c for w in level for c in alphabet
               if not any((w+c).endswith(x) for x in bad)}
    ids={w:i for i,w in enumerate(sorted(level))}
    g=[]
    for w in ids:
        r=[]
        for c in alphabet:
            s=w+c
            r.append(ids.get(s[1:] if n>1 else "",-1) if not any(s.endswith(x) for x in bad) else -1)
        g.append(tuple(r))
    return minimize(trim(g))

def ordinary(g):
    # Explicit preceding sign states; label a retained digit and optional 1.
    letters=[(2,1),(3,1),(3,-1),(4,1),(4,-1)]
    arcs=[[] for _ in range(2*len(g))]
    for i,r in enumerate(g):
        for prev in (0,1):
            start=2*i+prev
            for c,j in enumerate(r):
                if j<0: continue
                d,e=letters[c]; neg=int(e==-1); a=d-prev-neg; end=2*j+neg
                if neg:
                    k=len(arcs); arcs.append([(1,end)]); arcs[start].append((a,k))
                else: arcs[start].append((a,end))
    # NFA trim before subset construction.
    pred=defaultdict(set)
    for i,r in enumerate(arcs):
        for _,j in r: pred[j].add(i)
    live=set(range(len(arcs)))
    while True:
        nl={i for i in live if pred[i]&live and any(j in live for _,j in arcs[i])}
        if nl==live:break
        live=nl
    assert all(a in (1,2,3) for i in live for a,j in arcs[i] if j in live)
    state=frozenset(live); ids={state:0}; todo=[state]; out=[]
    for x in todo:
        row=[]
        for a in (1,2,3):
            y=frozenset(j for i in x for b,j in arcs[i] if a==b and j in live)
            if not y: row.append(-1); continue
            if y not in ids:ids[y]=len(ids);todo.append(y)
            row.append(ids[y])
        out.append(tuple(row))
    return minimize(trim(out))

def advance(g,states,c):
    return frozenset(g[i][c] for i in states if g[i][c]>=0)

def allowed(g,w):
    states=frozenset(range(len(g)))
    for c in w: states=advance(g,states,int(c)-1)
    return states

def exclusions(g,k):
    # enumerate all occurring prefixes; classify missing word independently
    # by testing suffix membership from *all* states, not paired pruning.
    todo=[("",frozenset(range(len(g))))]; ans=[]
    for w,x in todo:
        if len(w)==k:continue
        for c in "123":
            v=w+c;y=advance(g,x,int(c)-1)
            if y:todo.append((v,y))
            elif allowed(g,v[1:]):ans.append(v)
    return ans

def envelope(g,signed):
    letters=[(2,1),(3,1),(3,-1),(4,1),(4,-1)] if signed else [(1,1),(2,1),(3,1)]
    edges=[(i,c,j) for i,r in enumerate(g) for c,j in enumerate(r) if j>=0]
    # For each endpoint maintain lower/upper bounds on its min and max.
    # Start with coarse invariant intervals. Min/max monotone bounds
    # computed separately and formula signs handled by endpoint swap.
    def sides(past):
        L,H=(Fraction(-382,1000),Fraction(619,1000)) if signed and past else (Fraction(224,1000),Fraction(45,100)) if signed else (Fraction(263,1000),Fraction(792,1000))
        l,h=int(L*S),int(H*S)
        vals=[(l,h,l,h)]*len(g)
        for _ in range(78):
            a=[[] for _ in g]
            for i,c,j in edges:
                d,e=letters[c]
                if past:i,j=j,i
                z=vals[j]
                # monotonic derivative -e for both maps
                # correct min bounds from min when increasing, max when decreasing
                order=(0,1,2,3) if e==-1 else (3,2,1,0)
                num=(e if past else 1)*S*S
                b=[]
                for ix,k in enumerate(order):
                    den=d*S+(z[k] if past else e*z[k])
                    assert den>0
                    b.append(num//den if ix%2==0 else -((-num)//den))
                a[i].append(b)
            vals=[(min(v[0] for v in x),min(v[1] for v in x),max(v[2] for v in x),max(v[3] for v in x)) for x in a]
        return vals
    p,q=sides(True),sides(False)
    vals=[]
    for i,c,j in edges:
        d,e=letters[c]
        l,h=q[j][2:] if e>0 else (-q[j][1],-q[j][0])
        vals.append((d*S+p[i][2]+l,d*S+p[i][3]+h))
    lo,hi=max(v[0] for v in vals),max(v[1] for v in vals)
    assert lo<=hi
    return lo,hi

def floor18(p):
    a,b=p;assert a//10**18==b//10**18
    return a//10**18

def connected(g):
    for sign in [False,True]:
        reached={0}
        while True:
            more={j if not sign else i for i,r in enumerate(g) for j in r if j>=0 and (i if not sign else j) in reached}|reached
            if reached==more:break
            reached=more
        assert len(reached)==len(g)
def main():
    result=[]
    for w,o in zip(W,O):
        n=w["n"];g=blockgraph(w["forbidden"],"ABCDE");connected(g)
        assert len(g)==w["signed"] and sum(j>=0 for r in g for j in r)==w["signed_edges"]
        signed=floor18(envelope(g,True))
        og=ordinary(g);assert len(og)==w["ordinary"]
        reg=floor18(envelope(og,False))
        assert signed==reg==w["maximum_floor_18"]
        a,cycle,b=o["ordinary_pump"]; u,v=allowed(og,a),allowed(og,a[1:])
        def app(x,w):
            for c in w:x=advance(og,x,int(c)-1)
            return x
        assert app(u,cycle)==u and app(v,cycle)==v and not app(u,b) and app(u,b[:-1]) and app(v,b)
        k=o["least_safe_truncation"]; bans=exclusions(og,k)
        assert set(bans)==set(o["forbidden"])
        # Independent outer graph explicit: use only declared minimal absent words.
        current=blockgraph(bans,"123")
        (PathGraph:=pathlib.Path(__file__).with_name(f'outer-graph-{n}.json')).write_text(json.dumps(current)+'\n')
        assert len(current)==o["states"];connected(current)
        ceiling=floor18(envelope(current,False))
        assert ceiling==o["ceiling_floor"]
        prev=blockgraph([b for b in bans if len(b)<k],"123")
        a0,a1=envelope(prev,False); assert a0>41*S//10
        r=dict(n=n,signed_states=len(g),signed_ceiling_floor=signed,regular_states=len(og),ordinary_ceiling_floor=reg,
               outer_minimal_bans=len(bans),outer_k=k,outer_states=len(current),outer_ceiling_floor=ceiling,previous_height_bounds=[a0,a1])
        print(json.dumps(r),flush=True);result.append(r)
    return result
if __name__=="__main__":main()
