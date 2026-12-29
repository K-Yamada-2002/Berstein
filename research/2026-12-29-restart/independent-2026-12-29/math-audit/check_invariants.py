"""Light, independent checks of the combinatorial invariants used by restart."""
from pathlib import Path
from collections import defaultdict,deque,Counter
from fractions import Fraction as F
import sys,json
repo=Path(sys.argv[1]); chart=Path(sys.argv[2])
sys.path.insert(0,str(repo/'research/2026-12-29-restart'))
import post
from active import Controller
layers=json.loads((repo/'research/2026-12-25-revisable/branch/layers.json').read_text())
c=Controller(chart,layers)
adj=c.adj[:34]
# Ordinary rooted suffix census, without any of the newly forbidden words.
routes=[(set((6,)),'13'),(set((5,6)),'1213'),(set((4,)),'1213'),
        (set((18,19,20)),'213'),(set((2,3)),'213'),(set((1,)),'213'),
        (set((18,19,20)),'3')]
todo=[(1,()),(32,())];seen=set(todo);counts=Counter();matches=Counter()
for i,p in todo:
    if i in (8,27):
        h=[]
        for j,(orig,w) in enumerate(routes):
            if len(p)>=len(w) and p[-len(w)][0] in orig and ''.join(str(d) for _,d in p[-len(w):])==w:
                h.append(j)
        assert h and all((j<6)==(i==8) for j in h),(i,p,h)
        counts[i]+=1;matches.update(h)
    for d,j in enumerate(adj[i],1):
        if j<0:continue
        z=(j,(p+((i,d),))[-4:])
        if z not in seen:seen.add(z);todo.append(z)
ordinary_memory_states=len(seen)
# Independent labeled-progress DFA projected onto the owner's residual-string states.
rr=[(i,before+core+end) for starts,before,core,ends in post.SIMPLE
    for end in ends.split(',') for i in starts]
start_by=defaultdict(set)
for k,(i,w) in enumerate(rr):start_by[i].add((k,0))
owner,ee=post.graph()
oe={(i,d):j for i,d,j in ee}
num={r:i for i,r in enumerate(owner)}
def project(s):
    i,p=s
    return (i,tuple(sorted({rr[a][1][k:] for a,k in p})))
roots=[(i,frozenset()) for i in range(34)]
todo=roots.copy();seen=set(todo);checks=0
for cur in todo:
    i,p=cur;v=num[project(cur)]
    for d,j in enumerate(adj[i],1):
        if j<0:continue
        nxt=set()
        for a,k in p|start_by[i]:
            w=rr[a][1]
            if w[k]!=str(d):continue
            if k+1==len(w):break
            nxt.add((a,k+1))
        else:
            dest=(j,frozenset(nxt));k=num[project(dest)]
            assert oe[v,d]==k
            checks+=1
            if dest not in seen:seen.add(dest);todo.append(dest)
            continue
        assert (v,d) not in oe
        checks+=1
# Verify rank allowance over all possible G-live suffixes with full/menu states,
# using old core stock without invoking C++ allowance.
stock=defaultdict(set)
for starts,t,core,_ in post.old.SIMPLE:
    i=starts[0]
    if t:i=adj[i][int(t)-1]
    for k,d in enumerate(core):
        for j in (i,c.part[i]):
            if j>=0 and c.adj[j][int(d)-1]>=0:
                assert c.active[j]&(1<<int(d))
                stock[j].add(core[k:])
        i=adj[i][int(d)-1]
allow=Counter();terms=0;blocked=0;failure=0
for i,live in owner:
    for j in (i,c.part[i]):
        if j<0:continue
        cost=19
        for w in live:
            terms+=1
            if c.adj[j][int(w[0])-1]<0:blocked+=1;continue
            t=j;run=0
            for d in w:
                d=int(d)
                if not(c.active[t]&(1<<d)):break
                t=c.adj[t][d-1];assert t>=0;run+=1
            if w[:run] not in stock[j]:
                cost=0;failure+=1;break
            cost=min(cost,run)
        allow[cost]+=1
# Independent weak-suffix rank implications for all old core suffixes.
# Nonmatching hands discharge the duty. A matching hand either stops
# before completion, completes (impossible under the old rank), or
# makes the next digit unavailable through a partial menu.
weak_tests=0;complete_forbidden=0;carried=0;menu_discharged=0
for i,words in stock.items():
    if not words:continue
    assert c.active[i]
    for w in words:
        t=i
        for k in range(min(8,len(w))+1):
            for j in (t,c.part[t]):
                if j<0:continue
                for rank in range(1,min(len(w),19)+1):
                    weak_tests+=1
                    if k>=rank:
                        if k==len(w):complete_forbidden+=1
                        continue # first active run >= rank; old hand forbidden.
                    assert k<len(w)
                    d=int(w[k])
                    if c.adj[j][d-1]<0:
                        menu_discharged+=1;continue
                    assert c.active[j]&(1<<d)
                    charge=max(1,k)
                    assert rank-charge<=len(w)-k
                    carried+=1
            if k==len(w):break
            d=int(w[k]);assert c.active[t]&(1<<d)
            t=c.adj[t][d-1];assert t>=0
# Verify source shape preservation on actual rooted ordinary graph (exact).
shape_edges=0;partial=0;Q=1<<40
for i,row in enumerate(c.states[:34]):
    lo,hi=row[3:5]
    for d,j in enumerate(row[:3],1):
        if j<0:continue
        l,h=c.states[j][3:5]
        assert l*(d*Q+hi)<=Q*Q<=h*(d*Q+lo)
        shape_edges+=1
    j=c.part[i]
    if j>=0:
        l,h=c.states[j][3:5]
        assert l<=lo<=hi<=h;partial+=1
# Verify every ordinary state and every possible G-live augmentation can reach 2^infty.
rev=defaultdict(list)
for i,d,j in ee:rev[j].append(i)
dist={16:0};todo=[16]
for j in todo:
    for i in rev[j]:
        if i not in dist:dist[i]=dist[j]+1;todo.append(i)
assert len(dist)==len(owner) and max(dist.values())<=4 and (16,2,16) in ee
print(json.dumps(dict(ordinary_suffix_states=sum(counts.values()),ordinary_memory_states=ordinary_memory_states,
  histories_by_state=counts,history_matches=matches,augmented_progress_states=len(seen),projected_states=len(owner),
  transitions_checked=checks,allowances=allow,terms=terms,blocked=blocked,rejected_suffixes=failure,
  weak_rank_cases=weak_tests,complete_forbidden_cases=complete_forbidden,carried_cases=carried,menu_discharged_cases=menu_discharged,
  shape_edges=shape_edges,partial_inclusions=partial,padding_max=max(dist.values())),indent=2))
