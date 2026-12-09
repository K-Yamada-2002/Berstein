import json,sys
from pathlib import Path
from fractions import Fraction as F
def exact(j):
 out=set()
 for r in j['critical']:
  c={0:F(3)}
  for k in ('left','right'):
   a,b,d,q=map(int,r[k]['surd']);c[0]+=F(a,q)
   p=2
   while p*p<=d:
    while d%(p*p)==0:
     d//=p*p;b*=p
    p+=1
   if d==1:c[0]+=F(b,q)
   else:c[d]=c.get(d,F(0))+F(b,q)
  out.add(tuple((k,str(v))for k,v in sorted(c.items())if v))
 return sorted(out)
base=Path(sys.argv[1]);p=sorted(base.glob('*/guard.json'))
g=F('4.3734732412620088787063342110683')
for f in p:
 if f.parent.name.startswith(('mid-','static-')):continue
 j=json.loads(f.read_text())
 v=exact(j); t=f.parent/'transfer.json';z=json.loads(t.read_text())if t.is_file() and t.stat().st_size else None
 print(json.dumps(dict(word=f.parent.name,state_cases=j['states'],cap=j['exact_range'],exact=v,
 delta=float(g-F(j['exact_range'][1])),transfer=z)))
