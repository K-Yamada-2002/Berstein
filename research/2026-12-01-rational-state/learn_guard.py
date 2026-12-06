"""Counterexample-guided necessary language for exact rational Markov values."""
from pathlib import Path
from fractions import Fraction as F
import json,sys
from rational_cf_product import main
from point_guard import run,check_center,arm
height,relax,cap,*r=sys.argv[1:]
cutoff=F(height);bad=set(Path(relax).read_text().split())
out=Path('learn-'+height+'.snapshot')
limit=int(r[0])if r else 12
for i in range(limit):
    r=main(height,sorted(bad),'/',int(cap),True)
    s={k:v for k,v in r.items() if k not in ('prefixes','periods','language')}
    s.update(round=i,bans=len(bad))
    if r['status']!='exact-positive':
        print(json.dumps(s),flush=True);break
    guard=run(r,25)
    s['guard']=guard
    if not (guard['violations'] or guard['inconclusive']):
        out.write_text(json.dumps(r)+'\n')
        print(json.dumps(s),flush=True);break
    if guard['violations']==0:
        print(json.dumps(s),flush=True);break
    p,q=r['prefixes'];a,b=r['periods']
    u,v=arm(p,a),arm(q,b)
    def d(k):return 3 if not k else u(-k-1)if k<0 else v(k-1)
    indices=list(range(-len(p)-25-len(a),0))+list(range(1,1+len(q)+25+len(b)))
    new=set()
    for k in indices:
        if d(k)!=3 or check_center(d,k,25)[0]<=cutoff:continue
        j=next(i for i in range(1,26) if check_center(d,k,i)[0]>cutoff)
        w=''.join(str(d(k+z)) for z in range(-j,j+1))
        new.update((w,w[::-1]))
    assert new-bad
    s['new_necessary']=sorted(new-bad)
    print(json.dumps(s),flush=True)
    bad|=new
else:
    print(json.dumps(dict(height=height,status='round-capped-no-conclusion',bans=len(bad))))
