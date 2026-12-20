"""Find a chain using only entry atoms with integer-checked first moves.

Child rows remain the original fixed experimental mask. This is not a
closure check and does not certify the reported intervals.
"""
from pathlib import Path
from functools import cache
import json,csv,io,sys,subprocess
from inspect_wave import c,LOW,HIGH,BANS
from verify import Binding,inward

path=Path(sys.argv[1])
binary,chart=sys.argv[2:4]
pairs=list(dict.fromkeys(tuple(r['pair']) for f in sys.argv[4:]
                        for r in json.load(open(f))['common_guard']['chain']))
rows=path.read_bytes().splitlines()
b=Binding(c,rows)
same={}
for pair in pairs:
    candidate=list(b.bands(*pair))
    if candidate:
        same[pair]=candidate[0][2]['cell']
ids=sorted(set(same.values()))
text=subprocess.check_output([binary,chart,str(path),'16','8'],text=True,
                             input=''.join(f'{r}\n' for r in ids))
data=list(csv.DictReader(io.StringIO(text)))
checks={}
for s in data:
    r=int(s['row']);a=int(s['left'])
    if int(s['accepted']):checks.setdefault(r,[]).append(a)
def compress(v):
    a=d=-1
    for j in v:
        if j!=d:
            if a>=0:yield a,d
            a=j
        d=j+1
    if a>=0:yield a,d
bands=[]
for pair,idx in same.items():
    orig=rows[idx]
    mask=[p for a in compress(checks.get(idx,[])) for p in a]
    rows[idx]=' '.join(map(str,mask)).encode('ascii')
    bands.extend(b.bands(*pair))
    rows[idx]=orig
front=LOW;trace=[]
while front<HIGH:
    z=max((t for t in bands if t[0]<=front<t[1]),key=lambda t:t[1],default=None)
    if z is None:break
    lo,front,r=z;trace.append(r)
print(json.dumps(dict(input=path.name,roots=len(same),distinct_rows=len(ids),atom_checks=len(data),
                      rejected=[(int(x['row']),int(x['left'])) for x in data if x['accepted']=='0'],
                      reaches=inward(front,False,31),conditional_chain=trace,reaches_main=front>=HIGH,
                      all_child_rows_verified=False),indent=2))
