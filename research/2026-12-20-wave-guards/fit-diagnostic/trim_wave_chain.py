"""Trim speculative root bands to a sufficient finite chain using exact endpoints."""
from fractions import Fraction as F
import json,sys
from pathlib import Path
from inspect_wave import c,LOW,HIGH
from verify import Binding,inward
path=Path(sys.argv[1])
cert=json.load(open(sys.argv[2]))['common_guard']
assert cert['complete']
rows=path.read_bytes().splitlines()
b=Binding(c,rows)
table=[]
for r in cert['chain']:
    x=[z for z in b.bands(*r['pair']) if z[2]['run'][0]<=r['run'][0]
       and r['run'][1]<=z[2]['run'][1]]
    assert len(x)==1 and x[0][2]['cell']==r['cell']
    original=rows[r['cell']]
    rows[r['cell']]=(' '.join(map(str,r['run']))).encode('ascii')
    x=list(b.bands(*r['pair']))
    rows[r['cell']]=original
    assert len(x)==1 and x[0][2]['cell']==r['cell']
    table.append(x[0])
seams=[LOW]
for (a,d,_),(e,f,_) in zip(table,table[1:]):
    l,h=max(a,e,seams[-1]),min(d,f,HIGH)
    assert l<=h
    seams.append((l+h)/2)
seams.append(HIGH)
out=[]
for (lo,hi,r),start,stop in zip(table,seams,seams[1:]):
    assert lo<=start<stop<=hi
    a,d=r['run'];row=r['cell']
    original=rows[row]
    def covers(x,y):
        if x>=y:return False
        rows[row]=f'{x} {y}'.encode('ascii')
        l,h,_=next(b.bands(*r['pair']))
        return l<=start<stop<=h
    while covers(a+1,d):a+=1
    while covers(a,d-1):d-=1
    assert covers(a,d)
    rows[row]=original
    out.append(dict(cell=row,run=[a,d],pair=r['pair'],
                    required=[inward(start,False,28),inward(stop,True,28)]))
print(json.dumps(out,indent=2))
