import json,subprocess,sys
from pathlib import Path
repo=sys.argv[1];commit='37214f6'
b=json.load(open('bans.json'))
assert b==json.loads(subprocess.check_output(['git','-C',repo,'show',commit+':research/2026-12-20-width/maxima.json']))['cp35']['bans']
P={w[:i]for w in b for i in range(len(w))}
def move(s,d):
    t=s+d
    if any(t.endswith(w)for w in b):return None
    return max((x for x in P if t.endswith(x)),key=len)
E={s:{move(s,d)for d in '123'}-{None}for s in P}
S=P
while True:
    T=set().union(*(E[s]for s in S));assert T<=S
    if S==T:break
    S=T
for back in (False,True):
    Q={'222'}
    while True:
        R=Q|({s for s in S if E[s]&Q}if back else set().union(*(E[s]for s in Q)))
        if R==Q:break
        Q=R
    assert Q==S
N=sorted(S)
assert len(N)==128 and N[75]=='222' and N[0]=='111'
print(json.dumps(dict(owner=subprocess.check_output(['git','-C',repo,'rev-parse',commit],text=True).strip(),states=len(N),edges=sum(move(s,d)!=None for s in S for d in '123'),cut_o=N[75],cut_j=N[0]),indent=2))
