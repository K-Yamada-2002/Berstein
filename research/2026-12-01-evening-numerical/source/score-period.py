from pathlib import Path
from collections import defaultdict,Counter
from itertools import product
import subprocess,sys,os,json
root=Path('../pinned44-new/candidate')
B='1313,21312,311131213,312131113,3131,131212131'.split(',')
r=['111321/121331','11133/12132','11132/12133']
M=json.loads(root.with_suffix('.json').read_text())
W=M['ext'];L=M['geometry']; K={tuple(x):i for i,x in enumerate(L)}
raw=root.with_suffix('.dat').read_text().splitlines();n,e,l,h,t,p=map(int,raw[0].split()[1:7]);i=1+t+p+h-l+2
E=[]
for x in L:
    o=int(raw[i+1].split()[-1])+i+2
    E.append([W[j] for j,y in enumerate(raw[o:o+e]) if j and y!='-1'])
    i=o+e
assert len(E)==n and i==len(raw)
def pre(B):return {v[:i] for v in B for i in range(len(v))}
P=pre(B)
def ctx(w,P):return max((p for p in P if w.endswith(p)),key=len)
def score(A):
    Q=pre(A);stack=[('',0,'',''),('',1,'','')];seen=set(stack);H=defaultdict(set)
    while stack:
        p,i,t,x=stack.pop()
        if (p,i,t) in K:H[K[p,i,t]].add(x)
        for d in '123':
            if any(b in p+d for b in B) or any(a in x+d for a in A):continue
            u=(ctx(p+d,P),1-i,(t+d)[-2:],ctx(x+d,Q))
            if u not in seen:seen.add(u);stack.append(u)
    bad=lambda u: any(w in u for w in A)
    static=sum(sum(any(bad(q+w) for q in H[j]) for w in E[j]) for j in H)
    split=sum(sum(sum(bad(q+w) for w in E[j]) for q in H[j]) for j in H)
    affected=sum(any(any(bad(q+w) for q in H[j]) for w in E[j]) for j in H)
    return static,split,sum(map(len,H.values())),affected
candidates=set()
left='1212'+'1323'*12
right='11131212'+'1323'*12
full=left[::-1]+'3'+right
ctr=len(left)
for k in range(6,19):
    for i in list(range(4))+list(range(ctr-k+1,ctr+1))+list(range(ctr+1,ctr+13)):
        w=full[i:i+k]
        if len(w)==k:candidates.add(tuple(sorted({w,w[::-1]})))
rows=[]
for A in sorted(candidates):
    if any(any(x in s for x in A) for R in r for s in R.split('/')):continue
    s=score(A)
    if s[1]==0:continue
    rows.append((A,s))
rows.sort(key=lambda a:(a[1][0],a[1][2],a[1][1],a[0]))
selected=rows[:18]
# Keep diverse lengths/edge budgets, plus literal periodic patterns.
for k in range(6,17):
    selected+=sorted([x for x in rows if len(x[0][0])==k],key=lambda a:(a[1][2],a[1][1],a[0]))[:3]
for w in ('13231323','3231323','132313231323','32313231323','1323132313231323'):
    selected += [(A,z) for A,z in rows if w in A]
m={}
for A,S in selected:
    if A in m:continue
    try:
        cmd=[sys.executable,'-B','guard-fast.py',','.join(B+list(A)),*r]
        p=subprocess.run(cmd,env={**os.environ,'GUARD_BELLMAN':'1'},capture_output=True,text=True,timeout=20,check=True)
        X=[json.loads(x) for x in p.stdout.splitlines()]
        m[A]=[(y['display'],y['radicals']) for y in X]
    except (subprocess.TimeoutExpired,subprocess.CalledProcessError) as e:
        print(json.dumps(dict(bans=A,edges=S,error=type(e).__name__,tail=str(e.stderr)[-250:])),flush=True); continue
    print(json.dumps(dict(bans=A,edges=S,caps=m[A])),flush=True)
