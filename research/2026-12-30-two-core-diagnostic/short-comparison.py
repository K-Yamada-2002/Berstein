"""Exact comparison of terminal monitored-prefix feasibility in the old chart.
Does not claim closed coverage.  Every state, word and terminal menu included.
"""
import sys,json,time
from pathlib import Path
from collections import defaultdict
from hashlib import sha256
root=Path('../reserved/research').resolve();sys.path.insert(0,str(root/'2026-12-28-escape'))
from audit_landings import Chart,U,Q,N
C=Chart(Path('../rescache/state'))
words=((8,17,'11312112'),(8,21,'21311231'),(7,17,'1131211'),(7,21,'2131123'),(6,15,'131123'),(6,17,'1131211'),(5,15,'13112'),(5,21,'31211'))
pre=defaultdict(lambda:defaultdict(set))
for i,row in enumerate(C.adj[:34]):
    for d,j in enumerate(row,1):
        if j>=0:pre[j][d].add(i)
smallest=[[2*U]*9 for _ in range(N)]
maxima=defaultdict(int);by_end=defaultdict(list)
for n,(_,src,core) in enumerate(words):
    core=tuple(map(int,core))
    for d,sources in sorted(pre[src].items()):
        for size in range(1,len(core)+1):
            p=(d,)+core[:size]
            by_end[C.follow(min(sources),p)].append((n,size,sources,p))
seen=0
start=time.monotonic()
def walk(states,w):
    global seen
    i,j,k=states[0],states[-1],len(w)
    match=[]
    for n,size,sources,p in by_end[j]:
        if len(p)<=k and w[-len(p):]==p and not C.ordinary[states[k-len(p)]].isdisjoint(sources):
            match.append((n,size))
    for t in C.ends(j):
        seen+=1;l,h=C.diameter(i,t,w)
        smallest[t][k]=min(smallest[t][k],l)
        for n,size in match:
            key=n,size,t,k;maxima[key]=max(maxima[key],h)
    if k<8:
        for d,j2 in enumerate(C.adj[j],1):
            if j2>=0:walk(states+(j2,),w+(d,))
for i in range(N):walk((i,),())
allowed=defaultdict(int);c=C.ratio[0]
for (n,size,t,k),x in sorted(maxima.items()):
    for other in range(N):
        y=min(smallest[other][:9-k])
        if y==2*U:continue
        v=(U*Q*x+c*y-1)//(c*y)
        if v*Q>=U*c:allowed[n,size,t,other]=max(v,allowed[n,size,t,other])
rec=[]
for n,w in enumerate(words):
    counts={s:sum(1 for r,k,*_ in allowed if (r,k)==(n,s)) for s in range(1,len(w[2])+1)}
    possible=max((s for s,count in counts.items() if count),default=0)
    rec.append(dict(case=w,predecessors={d:sorted(q) for d,q in pre[w[1]].items()},counts=counts,max_prefix=possible,min_remaining=len(w[2])-possible))
print(json.dumps(dict(chart_sha256=sha256((Path('../rescache/state')/'chart').read_bytes()).hexdigest(),visited=seen,records=rec,allowed=[[n,s,t,b,v] for (n,s,t,b),v in sorted(allowed.items())],wall=time.monotonic()-start),indent=2))
