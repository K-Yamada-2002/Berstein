from pathlib import Path
import json,runpy,sys
K=runpy.run_path('extend-lib.py',run_name='hall_further')
out=Path(sys.argv[1]);out.mkdir(exist_ok=True)
for line in (Path('families.txt')).read_text().splitlines():
 name='bridge-witnesses-'+line.replace(',','-')+'.json'
 d=json.loads((Path('mid-root-matrix')/name).read_text()); U=d['unresolved'];hard=[]
 for q in U:
  w=None
  for n in [8,10,12,15]:
   w=K['witness'](q,len(d['states']),n,radius=48)
   if w:break
  if w:hard.append(dict(w,graph=q));print(json.dumps(dict(family=line,depth=n,graph=q)),flush=True)
 done={tuple(tuple(v)for v in x['graph'])for x in hard}
 d['certified'].extend(hard); d['unresolved']=[q for q in U if tuple(tuple(v)for v in q) not in done]
 (out/name).write_text(json.dumps(d))
