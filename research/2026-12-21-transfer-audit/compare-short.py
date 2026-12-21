"""Compare the two-sided SFT languages, not just their literal ban lists."""
from pathlib import Path
import json,sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'2026-12-20-levels'))
from levels import Language,digits,maximum
source=json.loads((here.parent/'2026-12-20-width/maxima.json').read_text())
short=json.loads((here/'dim-short.json').read_text())
def admits(a,b):
    l=Language([1,2,3],map(digits,a))
    live=set(l.states)
    while True:
        new={x for p in live for x in l.transitions[p].values() if x is not None}
        if live==new:break
        live=new
    words=[]
    for w in b:
        states=set(live)
        for d in w:
            states={n for p in states if (n:=l.step(p,int(d))) in live}
        if states:words.append(w)
    return words
out={}
for k,row in sorted(short.items()):
    b=row["bans"]
    cases={}
    for n in ('cp33','cp35'):
        a=source[n]["bans"]
        cases[n]=dict(new_admits_old_banned=admits(b,a),old_admits_new_banned=admits(a,b))
    out[k]=dict(maximum=maximum(b),comparisons=cases)
print(json.dumps(out,indent=2))
