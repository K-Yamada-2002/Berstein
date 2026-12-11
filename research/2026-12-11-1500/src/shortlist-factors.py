"""Single-word minimal short core candidates and exact finite word retention."""
from guard_frontier import *
from envelope import tables
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from itertools import chain
import sys
def measure(bs,n=72):
    P,state=tables(bs)
    V={u:0 for u in P};V['']=1
    E=[(u,state(u+d))for u in P for d in '123' if not any((u+d).endswith(w)for w in bs)]
    for _ in range(n):
        Z=dict.fromkeys(V,0)
        for u,v in E:Z[v]+=V[u]
        V=Z
    return sum(V.values())
def one(w):
    bs=B+[w]
    c=cap(bs)
    if 'cap' not in c:return None
    if F(c['cap'])>=F('4.3734732'):return None
    z=measure(bs)
    return {'word':w,'length':len(w),'count72':z,**c}
files=list(Path('raw').glob('*.json'))
sources={w for f in files for w in json.loads(f.read_text())['exhaust'] if '@' not in w}
# Add a central slice from each maximizing competitor, not all factors in the alphabet.
j=json.load(open('base18/marked-input.json'))
for c in j['critical']:
    u,v=c['left'],c['right']
    sources.add((u[0]+u[1]*8)[:22][::-1]+'3'+(v[0]+v[1]*8)[:22])
W=sorted({w[i:j]for w in sources for i in range(len(w))for j in range(i+7,min(len(w),i+25)+1)
          if not any(z in w[i:j] for z in B) and w[i:j] not in L and w[i:j] not in R and '3' in w[i:j]})
q=time.monotonic()
if __name__=='__main__':
    with ProcessPoolExecutor(2)as ex:out=list(filter(None,ex.map(one,W,chunksize=4)))
    original=measure(B)
    for item in out:item['retention']=item['count72']/original
    print(json.dumps(dict(source_words=len(sources),tested_words=len(W),start_count=original,wall=time.monotonic()-q,
       successful=sorted(out,key=lambda a:(-a['retention'],a['length'],F(a['cap'])))),indent=2))
