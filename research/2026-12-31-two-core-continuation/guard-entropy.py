"""Exact Collatz-Wielandt pressure at s=0 for rooted live monitors.
This compares symbolic entropy, not continued-fraction Hausdorff dimension."""
from fractions import Fraction as F
from pathlib import Path
import json
src=Path('reduced-mask-literal.py').read_text()
exec(src[:src.index('full,old,roots,stats=')])
newrules=json.loads(Path('post-context-literal.json').read_text())['rules']
secondrules=json.loads(Path('second-post-literal.json').read_text())['rules']
reduced=[[list(v)if isinstance(v,list)else v for v in r]for r in orig]
reduced[0][0]=[i for i in reduced[0][0]if i not in (30,31)]
out=[]
for name,rules in [('full',orig),('six_context',reduced),('refined_post',newrules),('second_post',secondrules)]:
    _,step,roots,stats=language(rules)
    V=list(roots);seen=set(V)
    for v in V:
        for d in (1,2,3):
            u=step(v,d)
            if u is not None and u not in seen:seen.add(u);V.append(u)
    idx={v:i for i,v in enumerate(V)}
    E=[[idx[u]for d in (1,2,3)if (u:=step(v,d))is not None]for v in V]
    assert len(V)==stats['monitor_vertices']
    # Primitive all-2 component contains every reachable vertex.
    root=next(i for i,row in enumerate(E)if i in row and step(V[i],2)==V[i])
    reach={root};todo=[root]
    for j in todo:
        for k in E[j]:
            if k not in reach:reach.add(k);todo.append(k)
    assert reach==set(range(len(V)))
    w=[1]*len(V)
    for k in range(300):
        v=[sum(w[j]for j in row)for row in E]
        lo=min(F(a,b)for a,b in zip(v,w));hi=max(F(a,b)for a,b in zip(v,w));w=v
    assert lo>1 and hi-lo<F(1,10**30)
    out.append(dict(name=name,vertices=len(V),edges=sum(map(len,E)),
                    spectral_radius_interval=[str(lo),str(hi)],display=[float(lo),float(hi)]))
for a,b in zip(out,out[1:]):
    assert F(a['spectral_radius_interval'][1])<F(b['spectral_radius_interval'][0])
print(json.dumps(dict(iterations=300,comparisons=out,
    scope='strict improvement in symbolic growth rate, not Hausdorff dimension or central cover'),indent=2))
