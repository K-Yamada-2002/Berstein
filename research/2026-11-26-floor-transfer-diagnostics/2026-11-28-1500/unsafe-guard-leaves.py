"""Generate exact finite upper-bound guard failures under a chosen base grammar."""
from fractions import Fraction as F
from functools import cache
import json,sys
bans=tuple(sys.argv[1].split(','))
R=int(sys.argv[2]); H=F(sys.argv[3])
J=(F(1,4),F(4,5))
@cache
def bounds(w):
    l,h=J
    for d in reversed(w):l,h=1/(int(d)+h),1/(int(d)+l)
    return l,h
def good(w):return all(b not in w for b in bans)
todo=[("","")];bad=[];n=0
while todo:
    l,r=todo.pop();n+=1
    a,b=bounds(l);c,d=bounds(r)
    if 3+b+d<=H:continue
    W=l[::-1]+"3"+r
    if len(l)==len(r)==R:
        bad.append((W, (3+a+c)>H));continue
    if len(l)<=len(r): ex=((l+k,r) for k in "123")
    else: ex=((l,r+k) for k in "123")
    todo.extend((p,q) for p,q in ex if good(p[::-1]+"3"+q))
print(json.dumps({"bans":bans,"R":R,"cap":str(H),"visited":n,"bad":len(bad),
                  "inevitable":sum(y for x,y in bad)}))
if len(sys.argv)>4:
 open(sys.argv[4],"w").write(json.dumps(bad,separators=(",",":"))+"\n")
