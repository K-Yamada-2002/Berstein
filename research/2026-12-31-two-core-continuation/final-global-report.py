from pathlib import Path
from hashlib import sha256
import json,sys
last=int(sys.argv[1]);r=json.load(open('global-initial-audit.json'));assert r['full_partition'] and r['targets']==1167207 and r['remaining']==23803
assert sha256(Path('global-active0.txt').read_bytes()).hexdigest()=='9d03fa49655452b94bbeb75b2fb9839ece75cd8cab647cb6addd271550e508a6'
reports=[];prev=23803
for j in range(last+1):
 a=json.load(open(f'global{j}-audit.json'));assert a['stage']==j and a['input']==prev and a['remaining']<=prev
 for k,n in [('input_sha256',j),('output_sha256',j+1)]:assert a[k]==sha256(Path(f'global-active{n}.txt').read_bytes()).hexdigest()
 assert sum(v['tested']for v in a['slices'])==prev and sum(v['remaining']for v in a['slices'])==a['remaining'];prev=a['remaining'];reports.append(a)
print(json.dumps({'targets':r['targets'],'ordinary_remaining':r['remaining'],'stages':reports,'remaining':prev,'closed':r['full_partition'] and prev==0},indent=2))
