import importlib.util,sys,json,subprocess
from fractions import Fraction as Q
from pathlib import Path
import os
spec=importlib.util.spec_from_file_location('m',Path(__file__).with_name('live-exact-mixed.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
for name,bans in [('old','131,132,231'),('alternate','131,213,312,313'),('relax','131,2132,2312,2313,3132')]:
 print(json.dumps(dict(name=name,bans=bans)),flush=True)
 for i in range(-10,10):
  L,H=Q(41,10)+Q(i,1000000),Q(41,10)+Q(i+1,1000000)
  z=m.trial(set(bans.split(',')),L,H)
  if z['result']=='attained_raw':
   r=subprocess.run(['python',str(Path(os.environ.get('BERSTEIN_OLD_SRC','../../2026-11-28-evening-lower-charts/src'))/'guard-finite.py'),bans,'20','409999/100000','/'.join(z['arms'])],capture_output=True,text=True)
   z['M_guard']=r.returncode==0
   if r.returncode:z['why']=r.stderr.splitlines()[-1]
  z['i']=i;print(json.dumps(z),flush=True)
