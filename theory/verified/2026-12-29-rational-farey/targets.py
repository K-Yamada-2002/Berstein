"""Generate exact guard-eligible candidate contexts for bounded Farey join search."""
import sys,json
import audit as a
from collections import Counter
base,patch=a.words()
targets=[];records=[]
for q in sorted(base):
    row=patch.get(q,base[q]);tag,u,v,b,c,d,e=row
    rule={"X":"S","Y":"F"}.get(tag,tag);bs=a.BANS[rule]
    L=(b,d);R=(c,e)
    odd=any(len(x)%2 for x in L)
    # The same initial extension on both sides preserves the conjugacy.
    for sym in range(2):
        m=1
        while min(len(u),len(v))+m*min(len(L[sym]),len(R[sym]))<31:m+=1
        a0,b0=u+L[sym]*m,v+R[sym]*m
        for swap,(A,B,X,Y) in enumerate(((a0,b0,L,R),(b0,a0,R,L))):
            ok,h=a.seam(q,A,B)
            if len(ok)<2 or "2" not in ok:continue
            H=a.proof_H(q,A,B)
            for last in range(2):
                A1=A+X[last]*4;B1=B+Y[last]*4
                assert a.proof_H(q,A1,B1)==H
                # The return words have all legal completions; this fourfold
                # fixed suffix is enough to check each join independently.
                n=max(map(len,bs))-1
                target=(str(q),sym,m,swap,last,ok,row,H,bool(odd),A1[-n:],B1[-n:][::-1],int(a.det(a.mat(a.complement(B1)))))
                records.append(target)
                targets.append((len(records)-1,repr(q),rule,*H,int(odd),A1[-n:],B1[-n:][::-1],int(a.det(a.mat(a.complement(B1))))))
with open("farey-targets.json","w") as f:json.dump(records,f,separators=(",",":"))
with open("farey-targets.txt","w") as f:
    for idx,(_,sym,m,swap,last,ok,row,H,odd,L,R,sign) in enumerate(records):
        q=records[idx][0];tag=row[0];rule={"X":"S","Y":"F"}.get(tag,tag)
        print(idx,q,rule,*H,int(odd),L,R,sign,file=f)
with open("farey-structured-targets.txt","w") as out:
    for idx,(q,sym,m,swap,last,ok,row,H,odd,L,R,sgn) in enumerate(records):
        tag,_,__,a,b,c,d=row;rule={"X":"S","Y":"F"}.get(tag,tag)
        X,Y=((b,d),(a,c)) if swap else ((a,c),(b,d))
        print(idx,q,rule,*H,int(odd),L,R,sgn,*X,*Y,file=out)
print(len(records), "targets",len({r[0] for r in records}), "base q", "max H",max(abs(k) for r in records for k in r[7]))
