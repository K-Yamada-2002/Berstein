from pathlib import Path
import json,subprocess,sys
source=Path(sys.argv[1]);S=Path(__file__).parent
roots=["11/12","11/132","11/133","11111/1212","12/12","11/11"]
for i,(pop,words) in enumerate(json.loads(source.read_text())):
  rule=",".join(words);passed={}
  for r in roots:
    s=subprocess.run(["node",str(S/"guard-raw-general.mjs"),rule,*r.split('/'),"8","217563/50000"],
                  capture_output=True,text=True,timeout=12)
    if s.returncode==0:passed[r]=True
    else:passed[r]=next((x for x in s.stderr.splitlines() if x.startswith("Error:")),s.stderr)
  print(json.dumps({"i":i,"population_l11":pop,"rules":rule,"root_guards":passed}),flush=True)
