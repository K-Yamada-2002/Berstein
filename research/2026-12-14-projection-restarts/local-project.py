import sys,json,tempfile,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"2026-12-13-shared-shapes"))
import verify as v
cases=(("five","4.1828349","4.1828357","1321/2232"),
       ("one","4.236067984","4.236067987","1111111111111111113112/1111111111111111121132"))
raw=json.loads((v.HERE/"entries.json").read_text())
with tempfile.TemporaryDirectory() as work:
 os.chdir(work)
 v.build(v.LEVELS/"check.cpp","check")
 v.build(v.HERE/"cover.cpp","cover")
 for lang,a,b,root in cases:
  print("checking",lang,file=sys.stderr,flush=True)
  m,geo=v.setup(lang); proof=v.table(lang); guard=v.ordinary(lang)
  initial=list(dict.fromkeys(x for r in raw if r["language"]==lang for group in [r["initial"],*r["supplements"]] for x in group))
  initial.append(root)
  for v.B in [2*10**11,10**12]:
   try: out=v.project(dict(language=lang,initial=initial,supplements=[],start=a,stop=b),m,proof,guard)
   except Exception as e: print("unknown",lang,v.B,type(e).__name__,e,flush=True)
   else: print(json.dumps(dict(language=lang,B=v.B,proof=proof,projection=out)),flush=True)
