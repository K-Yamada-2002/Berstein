import json,gzip
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import audit as a
# Digits beyond a radius of 28 can be arbitrary in J, so truncation is
# an outward bound; avoids quadratic-in-long-stem Fraction operations.
a.upper=lambda w:a.box(w[:28])[1]
base,patch=a.words();known=Counter()
for fn in ("farey-witnesses12.txt","farey-structured-witnesses.txt","farey-structured-witnesses24.txt"):
    for s in open(fn):
        q,sgn,*_=s.split();known[F(q)]+=1
dual=Path(__file__).resolve().parent/"source-dual.txt.gz"
table={}
for line in gzip.decompress(dual.read_bytes()).decode().splitlines():
    t,kind,e,f=line.split();q=F(t)
    assert q not in table
    tag,u,v,b,c,d,g=base[q]
    if kind=="S":rule="S";h,k=e,f
    else:
        rule={"X":"S","Y":"F"}.get(tag,tag)
        x,y=((b,c),(d,g))[int(kind)]
        h=u+x*6+("" if e=="-" else e)+x[::-1]*6
        k=v+y*6+("" if f=="-" else f)+y[::-1]*6
    table[q]=[rule,h,k,b[::-1],c[::-1],d[::-1],g[::-1]]
assert set(table)==set(base)
records=[];counts=Counter();caps={s:a.bulk(bs) for s,bs in a.BANS.items()}
with open("dual-targets.txt","w") as out,open("dual-structured-targets.txt","w") as st:
 for q in sorted(table):
    if known[q]==2:continue
    row=table[q];tag,u,v,b,c,d,e=row;bs=a.BANS[tag]
    L=(b,d);R=(c,e)
    # Independently require the same stronger guard as for original rows.
    if max(a.stem_upper(u,v,L,R,bs),caps[tag])>=q-F(1,1000):counts["guard-skip"]+=1;continue
    a.safe_tail(u,L,bs);a.safe_tail(v,R,bs)
    n=q.denominator
    M=a.mul(a.inv(a.mat(u)),a.mul((-n,q.numerator-3*n,0,n),a.mat(v)))
    for x,y in zip(L,R):assert a.mul(a.mat(x),M)==a.mul(M,a.mat(y)) and len(x)%2==len(y)%2
    nrec=len(records)
    for sym in range(2):
      m=1
      while min(len(u),len(v))+m*min(len(L[sym]),len(R[sym]))<31:m+=1
      a0,b0=u+L[sym]*m,v+R[sym]*m
      for swap,(A,B,X,Y) in enumerate(((a0,b0,L,R),(b0,a0,R,L))):
        ok,h=a.seam(q,A,B)
        if len(ok)<2 or "2" not in ok:continue
        H=a.proof_H(q,A,B)
        if max(abs(x) for x in H)>2**31:continue
        for last in range(2):
          A1=A+X[last]*4; B1=B+Y[last]*4
          assert a.proof_H(q,A1,B1)==H
          n=max(map(len,bs))-1
          r=(str(q),sym,m,swap,last,ok,row,H,any(len(x)%2 for x in L),A1[-n:],B1[-n:][::-1],a.det(a.mat(a.complement(B1))))
          i=len(records);records.append(r)
          print(i,str(q),tag,*H,int(r[8]),r[9],r[10],r[11],file=out)
          print(i,str(q),tag,*H,int(r[8]),r[9],r[10],r[11],*X,*Y,file=st)
    if len(records)>nrec:counts["guarded-base"]+=1
    else:counts["seam-skip"]+=1
json.dump(records,open("dual-targets.json","w"),separators=(",",":"))
print(len(records),counts,"max H",max(abs(x) for r in records for x in r[7]))
