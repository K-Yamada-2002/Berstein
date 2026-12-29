"""Run in the discovery work directory. Supply output directory as argument."""
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import json,gzip,sys
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
def records(path):return json.load(open(path))
def add(table,source,fn,forbid=frozenset()):
    for line in open(fn):
        q,sgn,idx,U,flip=line.split();r=source[int(idx)];assert q==r[0]
        key=(F(q),int(sgn))
        if key in forbid:continue
        assert key not in table
        sym,m,swap,last=r[1:5]
        table[key]=(q,sgn,str(sym),str(m),str(swap),str(last),U,flip)
def write_gzip(name,data):
    text="".join(" ".join(row)+"\n" for row in data).encode()
    (out/name).write_bytes(gzip.compress(text,mtime=0))
p={};source=records("farey-targets.json")
for fn in ("farey-witnesses12.txt","farey-structured-witnesses.txt","farey-structured-witnesses24.txt","farey-structured-witnesses2.txt"):
    add(p,source,fn)
write_gzip("farey-witnesses.txt.gz",(p[q] for q in sorted(p)))
d={};source=records("dual-targets.json")
rows={}
for fn in ("dual-witnesses12.txt","dual-structured-witnesses.txt"):
    for line in open(fn):
        q,sgn,idx,U,flip=line.split();r=source[int(idx)];assert q==r[0]
        key=(F(q),int(sgn))
        if key in p or key in d:continue
        sym,m,swap,last=r[1:5]
        d[key]=(q,sgn,str(sym),str(m),str(swap),str(last),U,flip)
        if F(q) in rows:assert rows[F(q)]==(q,*r[6])
        rows[F(q)]=(q,*r[6])
write_gzip("dual-farey-witnesses.txt.gz",(d[q] for q in sorted(d)))
write_gzip("dual-rows.txt.gz",(rows[q] for q in sorted(rows)))
c=Counter(q for q,sgn in set(p)|set(d))
print(len(p),len(d),len(c),sum(x==2 for x in c.values()),sum(x==1 for x in c.values()))
