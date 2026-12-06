"""Independent sufficient finite guard via exact background search and greedy extremal tails."""
from fractions import Fraction as F
from functools import cache
import json,sys,os
target=F(sys.argv[1]); R=int(sys.argv[2]); roots=[tuple(x.split("/")) for x in sys.argv[3:]]
bans=tuple(os.environ.get("GUARD_BANS","1313,3131,21312").split(","))
P={w[:i] for w in bans for i in range(len(w))}
J=(F(1,4),F(4,5))
assert R>=max(map(len,bans))
def good(w):return all(s not in w for s in bans)
def ctx(w):return max((p for p in P if w.endswith(p)),key=len)
for j in "123":
    a,b=1/(int(j)+J[1]),1/(int(j)+J[0])
    assert J[0]<=a<=b<=J[1]
@cache
def Fword(w):
    a,b=J
    for j in reversed(w):
        a,b=1/(int(j)+b),1/(int(j)+a)
    return a,b
# Ensure every ordered top-level branch is separated, so alternating
# lexicographic greedy choice selects a true extremum.
assert Fword("3")[1]<Fword("2")[0]<Fword("2")[1]<Fword("1")[0]
todo=[("","")]; far=0; leaves=0
while todo:
    u,v=todo.pop()
    far+=1
    if 3+Fword(u)[1]+Fword(v)[1]<=target:leaves+=1;continue
    assert len(u)<R or len(v)<R,(u,v,target)
    # Independent direction choice: split the currently larger actual cylinder.
    if len(v)==R or len(u)<R and Fword(u)[1]-Fword(u)[0]>=Fword(v)[1]-Fword(v)[0]:
        children=((u+j,v) for j in "123")
    else:children=((u,v+j) for j in "123")
    todo.extend((x,y) for x,y in children if good(x[::-1]+"3"+y))
@cache
def extremal(s,end_increasing):
    digits=""
    for i in range(70):
        d=next(x for x in ("123" if end_increasing else "321") if good(s+x))
        s,end_increasing=ctx(s+d),not end_increasing
        digits+=d
    return digits
@cache
def upper(w,s):
    return Fword(w+extremal(s,len(w)%2==0))[1]
counts=[]
for p,q in roots:
    assert good(p) and good(q)
    count=0; largest=F(0);danger=None
    for a,b in ((p,q),(q,p)):
        histories=[a]
        for j in range(1,R+1):
            if j>len(a):
                histories=[w+d for w in histories for d in "123" if good(w[-4:]+d)]
            for w in histories:
                assert len(w)>=j
                if w[j-1]!="3":continue
                count+=1
                # The two beyond-root continuations are independent and
                # each is optimized using the correct outward suffix.
                x=w[:j-1][::-1]+"3"+b
                y=w[j:]
                val=3+upper(x,ctx(b))+upper(y,ctx(w))
                if val>largest:largest,danger=val,(x,y)
                assert val<=target,(p,q,j,x,y,float(val),float(target))
    counts.append({"root":p+"/"+q,"competing_centers":count,
                   "near_upper_computed":str(largest),"near_upper_display":float(largest),"extremal_prefixes":danger})
print(json.dumps({"radius":R,"cap":str(target),"far_nodes":far,"far_leaves":leaves,"near":counts}))
