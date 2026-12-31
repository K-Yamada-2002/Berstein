"""The already independently verified 15-two conditional tracker uses
conservative legacy state-16 omissions. Bind its exact language to the
pair plan; no new unconditional/interval claim before pair closure."""
from pathlib import Path
from hashlib import sha256
import json,sys,subprocess,tempfile
R=Path('../berstein31/research/2026-12-29-twos').resolve();sys.path.insert(0,str(R));from branches import HERE,PLAN,CONFIG,instance,needed,TWO
from constants import Chart
cache=Path('../rescache/state').resolve();state=Chart(cache);state.past();active,bad=needed(Path('../e11/alarms').resolve());assert len(bad)==268
with open('pair-live.plan')as f:
 mask=list(map(int,next(f).split()));assert mask==active;assert int(next(f))==2
 p=[]
 for _ in range(2):
  r=next(f).split();n=int(r[0]);p.append((set(map(int,r[1:n+1])),r[-3],r[-2],r[-1] if r[-1]!='-' else ''))
 assert int(next(f))==1167207
 marks=set();unconditional=set()
 for l in f:
  i,z,h,k,j=map(int,l.split());assert j in (0,1);assert 0<=k<=5
  if j<0 or k==0 and p[j][1]=='-':unconditional.add((i,z))
  marks.add((i,z,h,k,j))
 assert len(marks)==1167207 and not unconditional
# Tracker split identical contextual activation into two disjoint source sets.
assert p[0][0]==set(TWO[0][0])|set(TWO[1][0]) and set(TWO[0][0]).isdisjoint(TWO[1][0]);assert p[0][1:]==TWO[0][1:]==TWO[1][1:];assert p[1][0]==set(TWO[2][0]) and p[1][1:]==TWO[2][1:]
D,info=instance('pair',state,active,bad);saved=json.load(open(R/'verification.json'))['tests']['pair'];assert sha256(D).hexdigest()==saved['input_sha256']
with tempfile.TemporaryDirectory()as t:
 prog=Path(t)/'track';subprocess.run(['g++','-std=c++17','-O3',str(R/'track.cpp'),'-o',str(prog)],check=True);receipt=json.loads(subprocess.check_output([prog,cache],input=D));assert all(saved[k]==v for k,v in receipt.items())
assert info['states']==47 and saved['run']==15 and receipt['steps'][-1]==[0,0,0,0]
print(json.dumps(dict(pair_marks=len(marks),old_conservative_state16_omissions=len(bad),pair_compulsory_omissions=len(unconditional),pair_added_cuts=0,tracker_language_equal=True,tracker_input_sha256=saved['input_sha256'],tracker_run=15,receipt=receipt),indent=2))
