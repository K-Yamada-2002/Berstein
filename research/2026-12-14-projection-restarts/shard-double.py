from fractions import Fraction as Q
from concurrent.futures import ThreadPoolExecutor
import sys,json,tempfile,os,subprocess
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-13-shared-shapes"))
import verify as v

cases=(("five","4.1","4.217","1321/2232"),("one","4.217","4.343892032320643313","1111111111111111113112/1111111111111111121132"))
raw=json.loads((v.HERE/"entries.json").read_text())
B=2*10**11
v.B=B
with tempfile.TemporaryDirectory() as work:
 os.chdir(work)
 v.build(v.LEVELS/"check.cpp","check")
 src=v.HERE/"cover.cpp"
 p=Path("highcap.cpp")
 p.write_text(src.read_text().replace("count>3200000","count>12000000"))
 v.build(p,"cover")
 for lang,a,b,root in cases:
  print("checking",lang,file=sys.stderr,flush=True)
  m,geo=v.setup(lang); proof=v.table(lang); guard=v.ordinary(lang)
  initial=list(dict.fromkeys(x for r in raw if r["language"]==lang for group in [r["initial"],*r["supplements"]] for x in group))
  initial.append(root)
  # Restart on exact rational shard boundaries. Successful shards and
  # holes are recorded separately; no interval is inferred from a failure.
  a,b=Q(a),Q(b)
  step=Q(1,250)
  shards=[]
  while a<b:
   z=min(a+step,b);shards.append((a,z));a=z
  def project(ab):
   x,y=map(str,ab)
   menu=initial + (["1111111111311311/1111111112211212"] if (x,y)==("4233/1000","4237/1000") else [])
   try: out=v.project(dict(language=lang,initial=menu,supplements=[[]],start=x,stop=y),m,proof,guard)
   except subprocess.CalledProcessError as e: return dict(language=lang,lo=x,hi=y,status="unknown",returncode=e.returncode)
   else: return dict(language=lang,B=B,status="accepted",proof=proof,projection=out)
  with ThreadPoolExecutor(max_workers=5) as ex:
   for out in ex.map(project,shards): print(json.dumps(out),flush=True)
