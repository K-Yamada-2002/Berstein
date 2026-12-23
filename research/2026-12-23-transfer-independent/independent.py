"""Independent arithmetic/automaton audit; no Berstein imports."""
from fractions import Fraction as F
import json,sys,os
from pathlib import Path
from collections import deque
from functools import lru_cache
R=Path(os.environ.get("BERSTEIN_ROOT", Path(__file__).resolve().parents[2]))
base=R/"research/2026-12-20-width/maxima.json"
audit=R/"research/2026-12-21-transfer-audit"
cp=json.loads(base.read_text())
short=json.loads((audit/"dim-short.json").read_text())
rlx=json.loads((audit/"relaxed-language.json").read_text())
X=['131','2313','21322','21323','123121']
A=['131','2313','21322','21323','1123121','2123121']
B=['131','2313','21322','21323','1123121','1231212','1231213']
def revclose(b):return sorted(set(b)|{x[::-1] for x in b})
langs={name:row['bans'] for name,row in cp.items() if name in ("cp33","cp35")}
langs.update({name:row['bans'] for name,row in short.items()})
langs.update(relaxed=rlx['bans'])
@lru_cache(None)
def box(w):
    a,b=F(1,4),F(4,5)
    for d in w[::-1]:a,b=1/(int(d)+b),1/(int(d)+a)
    return a,b
def guard(bans,t):
    stack=[("","")]
    n=0; mx=F(0);depth=0
    while stack:
        l,r=stack.pop();n+=1
        a,b=box(l);c,d=box(r)
        upper=3+b+d
        if upper<t:mx=max(mx,upper);continue
        if len(l)+len(r)>100:raise RuntimeError((l,r,upper))
        depth=max(depth,len(l)+len(r))
        left=b-a>=d-c
        for k in "123":
            s,v=(l+k,r) if left else (l,r+k)
            full=s[::-1]+"3"+v
            if not any(w in full for w in bans):stack.append((s,v))
    assert 2+2*F(4,5)<t
    return dict(nodes=n,largest_upper=str(mx),depth=depth)
def graph(bans):
    P=set(w[:k] for w in bans for k in range(len(w)))
    E={}
    for p in P:
        E[p]={}
        for a in "123":
            v=p+a
            if any(v.endswith(w) for w in bans):continue
            E[p][a]=max((w for w in P if v.endswith(w)),key=len)
    # two-sided live states: repeated removal of zero indegree/outdegree
    live=set(E)
    while True:
        targets={v for p in live for v in E[p].values() if v in live}
        after={p for p in live&targets if any(v in live for v in E[p].values())}
        if after==live:break
        live=after
    assert live
    def reach(seed,edge):
        q=deque([seed]);seen={seed}
        while q:
            for v in edge[q.popleft()]:
                if v not in seen:seen.add(v);q.append(v)
        return seen
    f={p:{v for v in E[p].values() if v in live} for p in live}
    b={p:{v for v in live if p in f[v]} for p in live}
    seed=next(iter(live));scc=reach(seed,f)==reach(seed,b)==live
    return E,live,scc
def admits(E,live,w):
    active=set(live)
    for a in w:active={E[p][a] for p in active if a in E[p] and E[p][a] in live}
    return bool(active)
def witnesses():
    core=set(langs['cp35'])
    assert len(core)==41
    poisons={}
    for name,threshold,badcount in [('redundant-bans.json',F("4.09999"),21),('thin-second.json',F(89799781,21900000),15)]:
        data=json.loads((audit/name).read_text());seen=set();n=0;safe=set()
        for w,x in data.items():
            orb={w,w[::-1]};assert not seen&orb;seen|=orb
            if x['result']=='safe':safe|=orb;continue
            assert x['result']=='unsafe'
            L,R=x['prefix']; remain=core-orb
            word="2"*10+L[::-1]+"3"+R+"2"*10
            assert not any(s in word or '3' not in s for s in remain)
            lower=3+box(L)[0]+box(R)[0]
            assert lower>threshold
            n+=1
        assert seen==core and n==badcount
        if safe:assert set(langs['relaxed'])==core-safe
        poisons[name]=n
    return poisons
if __name__=="__main__":
    gs={k:graph(v) for k,v in langs.items()}
    out={}
    for n,b in langs.items():
        g,live,scc=gs[n]
        assert set(b)==set(w[::-1] for w in b) and all('3' in w for w in b)
        assert scc and any(g[p].get('2')==p for p in live)
        hub=''
        for k in '2'*max(map(len,b)):hub=g[hub][k]
        assert hub in live and g[hub]['2']==hub
        reached={hub};distance=0
        while reached!=live:
            reached|={p for p in live if any(v in reached for v in g[p].values())}
            distance+=1
        row={'count':len(b),'length':max(map(len,b)),'states':len(live),'strongly_connected':scc,'to_hub':distance}
        t=F("4.100440407") if n=="relaxed" else (F("4.099367227987488") if n in ("short13","X","A","B") else F("4.09999"))
        row['guard']=guard(b,t)
        row['admitted_foreign_bans']={m:[w for w in bb if admits(g,live,w)] for m,bb in langs.items() if m!=n}
        out[n]=row

    out['deletion_witnesses']=witnesses()

    qs={F(n,d) for d in range(1,221) for n in range((41*d+9)//10,(113*d)//25+1)}
    assert len(qs)==6184 and sorted(qs)[:2]==[F(41,10),F(898,219)]
    assert F("4.100440407")<F(898,219)-F(1,100000)
    out['rationals']={'count':len(qs),'first':str(sorted(qs)[0]),'next':str(sorted(qs)[1])}
    print(json.dumps(out,indent=2))
