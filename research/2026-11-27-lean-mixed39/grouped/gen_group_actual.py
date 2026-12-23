"""Reuse pinned semantic emitter's actual periodic endpoint labels for the selected cell."""
from pathlib import Path
import os,runpy,sys,tempfile
cwd=Path.cwd();graph=cwd/sys.argv[1];meta=cwd/sys.argv[2]
with tempfile.TemporaryDirectory() as work:
    prev=sys.argv[:]
    try:
        os.chdir(work);sys.argv=[str(cwd/'emit_raw.py'),str(graph),str(meta)]
        e=runpy.run_path(sys.argv[0])
    finally:
        os.chdir(cwd);sys.argv=prev
import re
m=re.search(r'def originalTails : Array Nat := #\[([0-9, ]+)\]',Path('Mixed39BoundPilot.lean').read_text())
assert m
ids=[int(a) for a in m.group(1).split(',')]
tables=[e['side_maps'][0][i] for i in ids]
def ar(s):return '#['+', '.join(s)+']'
assert all(c and set(p+c)<={'1','2','3'}for p,c in tables)
out=ar(f'({ar(a)},{ar(b)})'for a,b in tables)
Path('Mixed39GroupActual.lean').write_text(Path('GroupActual.template').read_text().replace('@PROFILES@',out).replace('@COUNT@',str(len(ids))))
print("actual attained tail labels",len(ids))

m=re.search(r'def originalExtensions : Array Nat := #\[([0-9, ]+)\]',Path('Mixed39BoundPilot.lean').read_text())
assert m
ids=[int(a) for a in m.group(1).split(',')]
moves={a:(u,p,q) for a,_,u,_,_,p,q in e['side_moves'][0]}
def expanded(p):
    assert len(p)>0 and 8%len(p)==0
    return ar(p*(8//len(p)))
records=[]
for i in ids:
    u,lo,hi=moves[i]
    records.append('⟨['+', '.join(u)+'], '+expanded(lo)+', '+expanded(hi)+'⟩')
text=Path('ActualTransport.template').read_text().replace('@FOLLOW@',ar(records))
Path('Mixed39ActualTransport.lean').write_text(text)
