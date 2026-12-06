"""Choose one new reversal-closed restriction from an attained optimizer.

Screen the exact background only. The fraction/radical tops do not prove
any interval, and arm compatibility does not imply splice or closure.
"""
from pathlib import Path
import json,subprocess,sys
base,rootfile,out=sys.argv[1:4]
tool=str(Path(__file__).with_name('max-background-queue.py'))
B=base.split(',')
a=json.load(open(rootfile))['chain']
grafts={str(x) for row in a for x in row[2:4]}
def compute(b):
 p=subprocess.run([sys.executable,tool,','.join(b)],capture_output=True,text=True)
 if p.returncode: return None
 return json.loads(p.stdout)
cur=compute(B)
(left,leftCycle),(right,rightCycle)=cur['win']
word=((left+leftCycle*5)[::-1]+'3'+right+rightCycle*5)
C=set()
for n in range(3,9):
 for i in range(len(word)-n+1):
  w=word[i:i+n]
  C.add(tuple(sorted({w,w[::-1]})))
results=[]
for new in sorted(C):
 if any(w in b for w in B for b in new):continue
 p=compute([*B,*new])
 if p is None:continue
 remain=sorted(x for x in grafts if not any(w in x for w in new))
 states=len({w[:k] for w in p['bans'] for k in range(len(w))})
 results.append(dict(new=new,old_graft_arms_kept=len(remain),old_graft_arms=len(grafts),formal_prefix_states=states,cap=p))
results.sort(key=lambda x:(x['cap']['near'][0],-x['old_graft_arms_kept'],x['formal_prefix_states']))
Path(out).write_text(json.dumps(results,indent=2)+'\n')
print(len(results))
for v in results[:30]:
 print(v['new'],v['old_graft_arms_kept'],v['formal_prefix_states'],v['cap']['near'][0])
