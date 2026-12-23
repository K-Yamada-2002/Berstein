import sys,json
from pathlib import Path
H=Path(__file__).resolve().parent;W=H.parent/'2026-12-20-width'
sys.path.insert(0,str(W))
from chart import Chart,UNIT
idx=int(sys.argv[1]);mem=int(sys.argv[2]);group=sys.argv[3];w=int(sys.argv[4]);grid=int(sys.argv[5])
out=Path(sys.argv[6]);out.mkdir(exist_ok=True)
e=json.loads((H/'candidates.json').read_text())[idx]
c=Chart(tuple(e['bans']),w,grid,'2.42',memory=mem,split=('11','12','21','111') if mem==2 else (),group=group)
print('states',c.n,'ordinary',len(c.reps),'max',e['maximum']['upper'],flush=True)
with (out/'graph').open('w') as f:
 print(c.n,UNIT,file=f)
 for i,(row,r,ends) in enumerate(zip(c.edges,c.shapes,c.ends)):
  word=''.join(map(str,c.reps[i])) if i<len(c.reps) else '-'
  print(*row,*r,*ends,word,c.partial[i],file=f)
 if c.group=='23+12':print(*c.second,file=f)
c.write(out/'chart',64)
(out/'config.json').write_text(json.dumps(dict(source=e,mem=mem,group=group,width=w,grid=grid),indent=2))
