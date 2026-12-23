"""Independent replay of the CP26 proximity extension to 4.312."""
import os,sys,json
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
import replay as R

D=R.here/"extension"
def read(n):return json.loads((D/n).read_text())
chain=read("chain.json");recs=read("chain-receipt.json");gaps=read("gaps.json");fills=read("fill-receipt.json")
assert len(chain)==len(recs)==16 and len(gaps)==len(fills)==28
front=F("4.27")
for e in chain:
 assert F(e["lo"])==front and F(e["hi"])>front
 front=F(e["hi"])
assert front==F("4.312")
with TemporaryDirectory() as temp:
 work=Path(temp);c=R.Chart(tuple(R.B.split()),32,96,"2.42",memory=1,group="23+12");c.write(work/"chart",64)
 assert R.digest(work/"chart")== (R.here/"chart.sha256").read_text().strip()
 for name in ["net","net_replay","net_exclude"]:
  R.run([os.environ.get("CXX","c++"),"-O3","-std=c++20",R.here/(name+".cpp"),"-o",work/name])
 def check_state(e):
  for w,st in zip(e["pair"],e["state"]):assert c.index[c.key(tuple(map(int,w)))]==st
 eps="0.00000001"; all_gaps=[]
 for i,(e,r) in enumerate(zip(chain,recs)):
  assert r["entry"]==i
  check_state(e)
  f=D/f"gaps-{i}.tsv" if r["status"]==2 else None
  if f:
   all_gaps += [dict(entry=i,gap=list(map(int,l.split()))) for l in f.read_text().splitlines()]
  print("extension",i,R.replay_net(work,e,eps,r,f,D/f"exclusion-{i}.log" if f else None),flush=True)
 assert all_gaps==gaps
 for i,(g,e) in enumerate(zip(gaps,fills)):
  a,b=g["gap"];assert e["gap"]==i and e["passed"]
  assert F(e["lo"])<=F(a,R.Q)<F(b,R.Q)<=F(e["hi"]);check_state(e)
  print("extension fill",i,R.replay_net(work,e,eps,e),flush=True)
print("16 entries, 28 complementary windows covered to 1e-8.")
