from pathlib import Path
import json,sys,subprocess
repo=Path(sys.argv[1]).resolve()
assert subprocess.check_output(['git','-C',str(repo),'rev-parse','HEAD'],text=True).strip()=='443542328f41d41fa0f630e4a5a6fd294cac20e4'
sys.path.insert(0,str(repo/'research/2026-12-28-run'))
import eleven
old=json.load(open('old-machine-input.json'))
base=json.load(open(repo/'research/2026-12-20-width/hazel.json'))['bans']
base_old=json.load(open('old-input.json'))['hazel']['bans']
assert base==base_old
rules=eleven.SIMPLE
assert len(rules)==11
adj=eleven.d.guard.q.chart_data()
assert json.loads(json.dumps(adj))==old['edges']
a={'source':'443542328f41d41fa0f630e4a5a6fd294cac20e4','bans':base,'edges':adj,'reps':old['reps'],'rules':rules}
print(json.dumps(a,indent=2))
