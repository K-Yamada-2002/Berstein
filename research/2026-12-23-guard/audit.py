"""Second guard check with integer continuants and adaptive side selection."""
from functools import lru_cache
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BANS = json.loads((HERE.parent/"2026-12-20-width/hazel.json").read_text())["bans"]
LIMIT = 431189978244994313001117328
DEN = 10**26
BLOCK = "2313"*5


@lru_cache(None)
def hull(w):
    a,b,c,d = 0,1,1,0
    for t in w:
        a,b,c,d = int(t)*a+b,a,int(t)*c+d,c
    lo,hi = (4*a+b,4*c+d),(5*a+4*b,5*c+4*d)
    if len(w)%2:
        lo,hi = hi,lo
    return hi,(hi[0]*lo[1]-lo[0]*hi[1],lo[1]*hi[1])


def visit(index, left, right):
    known = {0:"3"}
    known.update({-i:d for i,d in enumerate(left,1)})
    known.update({i:d for i,d in enumerate(right,1)})
    if known.get(index,"3") != "3":
        return 0
    count = 0
    stack = [("","")]
    while stack:
        x,y = stack.pop()
        count += 1
        (a,b),(u,v) = hull(x)
        (c,d),(r,s) = hull(y)
        if (a*d+b*c)*DEN <= (LIMIT-3*DEN)*b*d:
            continue
        assert min(len(x),len(y)) < 34
        back = len(y)==34 or (len(x)<34 and u*s>r*v)
        pos = index-1-len(x) if back else index+1+len(y)
        for digit in known.get(pos,"123"):
            l,h = (x+digit,y) if back else (x,y+digit)
            word = l[::-1]+"3"+h
            start = index-len(l)
            arms = [word] if start>0 else [word[:-start][::-1],word[1-start:]]
            if all(not any(w in arm for w in BANS+[BLOCK]) for arm in arms):
                stack.append((l,h))
    return count


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    print("ordinary",visit(35,"",""))
    for a,b in [("111111","1231"),("1231","111111")]:
        print(a,b,sum(visit(k,a,b) for k in range(1,35)))
