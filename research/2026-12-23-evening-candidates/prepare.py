"""Regenerate a candidate graph/chart from an augmented proven background."""
from pathlib import Path
import sys,json
repo=Path(sys.argv[1]);sys.path.insert(0,str(repo/"research/2026-12-20-width"))
from chart import Chart,UNIT
d=json.load(open(sys.argv[2]));out=Path(sys.argv[3]);out.mkdir(exist_ok=False)
W,D,mem=int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6])
group=sys.argv[7]
split=tuple(["11","12","21","111"]) if mem==2 else ()
c=Chart(tuple(d["bans"]),W,D,'2.42',memory=mem,group=group,split=split)
with (out/"graph").open("w") as f:
 print(c.n,UNIT,file=f)
 for i,(row,r,e) in enumerate(zip(c.edges,c.shapes,c.ends)):
  print(*row,*r,*e,''.join(map(str,c.reps[i])) if i<len(c.reps) else '-',c.partial[i],file=f)
 if c.group=="23+12":print(*c.second,file=f)
c.write(out/"chart",64)
cfg=dict(bans=d["bans"],name=out.name,width=W,grid=D,scale="2.42",memory=mem,group=group,split=split,roots=[],radius=d["radius"],stems=d["stems"],period=d["period"],algebraic=d["algebraic"],background_upper=d["upper"],depth=8,ratio_parts=64,shape_parts=16)
(out/"config.json").write_text(json.dumps(cfg,indent=2)+"\n")
print(c.n,len(c.reps),W,D,flush=True)
