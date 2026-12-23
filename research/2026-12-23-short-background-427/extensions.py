"""Exhaustively classify 7-local symmetric supersets of six-language
at cap 4.28. Uses fixed alphabet, finite forbidden words; no interval assertion."""
import sys,itertools,json
from pathlib import Path
from fractions import Fraction as F
B=next(q for q in Path(__file__).resolve().parents if (q/'research/2026-12-20-width').is_dir())/'research'/'2026-12-20-width'
sys.path.insert(0,str(B))
from maxima import maximum
from audit_six import words,legal,F4,F6
W={w for w in words(7) if legal(w,F4) and not legal(w,F6)}
orbits=sorted({min(w,w[::-1]) for w in W})
out=[]
for i in range(2**len(orbits)):
 ban=F4|{x for j,w in enumerate(orbits) if i>>j&1 for x in(w,w[::-1])}
 try:r=maximum(tuple(sorted(ban)))
 except Exception as e:r={'error':str(e)}
 print(i,sorted(ban),r,flush=True)
 out.append(dict(mask=i,bans=sorted(ban),result=r))
print(json.dumps(out,indent=2))
