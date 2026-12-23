import sys,json,os,subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from time import perf_counter
src=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(src)); import reproduce as r
# Source files untouched; all work files in a temporary directory.
with TemporaryDirectory() as tmp:
 w=Path(tmp)
 for n,p in [('net',r.NET/'net.cpp'),('net_replay',r.NET/'net_replay.cpp'),('target_net',src/'target_net.cpp')]:
  r.run(['g++','-O3','-std=c++20',p,'-o',w/n])
 for i in [12,5,2]:
  e=json.loads((src/'certificates'/f'{i:02d}.json').read_text())
  t=perf_counter();r.replay_one(e,w,i);print('actual wall',i,perf_counter()-t,flush=True)
