import json,sys,subprocess
from pathlib import Path
from fractions import Fraction as F
R,D=map(Path,sys.argv[1:3]);cfg=json.load(open(D/'cfg.json'));r=json.load(open(D/'root-binding.json'));cap=F('4.2881');G=R/'research/2026-12-04-finite-guard'
a=[str(cap),'24','/'.join(r['pair']),','.join(cfg['bans'])]
P=json.loads(subprocess.check_output([sys.executable,'-B','-S',str(G/'finite-guard.py'),*a],text=True))
J=json.loads(subprocess.check_output(['node',str(G/'check-directed.mjs'),*a],text=True))
for ans in P,J:
 assert ans['passed'] and ans['root']==r['pair'] and F(ans['threshold'])==cap and ans['radius']==24 and ans['bans']==cfg['bans']
 assert {v['position']for v in ans['near']}==set(range(-24,25))-{0}
assert all(v['passed']and v.get('unresolved_count',len(v.get('unresolved',[])))==0 for v in P['near']+[P['bulk']])
assert all(0<=v['ok']<=v['visits']for v in J['near']+[J['bulk']])
pads=P['padding'];assert set(pads['pads'])=={w[:k]for w in cfg['bans']for k in range(len(w))if not any(b in w[:k]for b in cfg['bans'])};assert pads['pairs']==len(pads['pads'])**2 and pads['separator']==max(map(len,cfg['bans']))
print(json.dumps(dict(root=r['pair'],cap=str(cap),near=48,bulk_cases=P['bulk']['cases'],near_cases=sum(v['cases']for v in P['near']),bulk_visits=J['bulk']['visits'],near_visits=sum(v['visits']for v in J['near']),padding=pads),indent=2))
