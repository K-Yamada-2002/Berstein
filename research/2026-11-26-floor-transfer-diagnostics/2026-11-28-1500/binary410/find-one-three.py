"""Match exact guarded mirror tails into a provable binary-only product gap."""
from bisect import bisect_left
from fractions import Fraction as Q
from math import sqrt
from pathlib import Path
import json,sys

# Depth-15 binary covering bound (Q48, target is 3 plus these coordinates).
U=1<<48
lo,hi=3+Q(309622569774782,U),3+Q(309622569861103,U)
# Choose an inset, not an endpoint of the binary excluded interval.
inlo,inhi=lo+(hi-lo)/5,hi-(hi-lo)/5
bl,bh=float(inlo-3),float(inhi-3)
forbidden=("131","2312","2313","2132","3132")
tlo=Q(414213562373095048801688724209698078569,10**39)
thi=tlo+Q(1,10**39)
assert (1+tlo)**2<2<(1+thi)**2

def legal(pref):
    return not any(z in pref[-4:] for z in forbidden)
def vals(root,deep,limit):
    rows=[]
    def walk(p,d,s,a,b,c,e):
        if d==deep:
            if any(z in p[-3:]+"2222" for z in forbidden):return
            if s!=limit:return
            x=sqrt(2)-1
            v=(a*x+b)/(c*x+e)
            rows.append((v,p,(a,b,c,e)))
            return
        for z in range(1,4 if s<limit else 3):
            w=p+str(z)
            if legal(w):
                walk(w,d+1,s+(z==3),b,a+z*b,e,c+z*e)
    a,b,c,d=1,0,0,1
    for z in map(int,root): a,b,c,d=b,a+z*b,d,c+z*d
    walk(root,len(root),0,a,b,c,d)
    return rows
def exact(m):
    a,b,c,d=m
    return sorted((a*t+b)/(c*t+d) for t in (tlo,thi))
length=int(sys.argv[1]) if len(sys.argv)>1 else 17
a=vals("12",length,0)
b=sorted(vals("21",length,1))
v=[row[0] for row in b]
print("candidates",len(a),len(b),flush=True)
for x,p,m in a:
    j=bisect_left(v,bl-x)
    while j<len(b) and x+v[j]<=bh:
        _,q,n=b[j]; l,h=exact(m);r,s=exact(n)
        if inlo<=3+l+r<=3+h+s<=inhi:
            data={"prefixes":[p,q],"tail":"2 periodic","lower":str(3+l+r),"upper":str(3+h+s),
                  "lo_display":float(3+l+r),"hi_display":float(3+h+s),
                  "binary_exclusion":[str(lo),str(hi)],"bans":forbidden}
            print(data)
            Path("one-three-point.json").write_text(json.dumps(data,indent=2)+"\n")
            sys.exit(0)
        j+=1
print("no candidate")
sys.exit(1)
