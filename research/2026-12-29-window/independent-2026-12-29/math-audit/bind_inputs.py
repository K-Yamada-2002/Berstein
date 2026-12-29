"""Bind transcribed old rules, specialized conditions, and chart to pinned owner source."""
from pathlib import Path
import sys,json,hashlib,subprocess
p=Path(__file__).resolve().parent
repo=Path(sys.argv[1]).resolve()
assert subprocess.check_output(['git','-C',str(repo),'rev-parse','HEAD'],text=True).strip().startswith('2d7d427')
sys.path.insert(0,str(repo/'research/2026-12-29-window'))
import postwindow as w
r=json.load(open(p/'rules-input.json'));m=json.load(open(p/'machine-input.json'))
normalize=lambda x:json.loads(json.dumps(x))
assert normalize(w.old.SIMPLE)==r['original']
assert normalize(w.expansions())==r['expansions']
assert normalize(w.SIMPLE)==m['rules']
assert normalize(w.G.q.chart_data())==m['edges']
assert json.load(open(p/'input.json'))['hazel']==json.load(open(repo/'research/2026-12-20-width/hazel.json'))
print(json.dumps({'owner':subprocess.check_output(['git','-C',str(repo),'rev-parse','HEAD'],text=True).strip(),
                  'rules':len(r['codes']),'contextual_rules_source_match':True,'chart_source_match':True},indent=2))
