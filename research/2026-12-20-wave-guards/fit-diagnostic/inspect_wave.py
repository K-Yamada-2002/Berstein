"""Bind six physical Wave roots to rows. Reports candidate bands, not closure."""
from pathlib import Path
import json
import sys,os
from fractions import Fraction as F

D=Path('research/2026-12-20-width')
sys.path.insert(0,str(D.resolve()))
from chart import Chart
from verify import Binding,inward

BANS='111312 12131 13121 1313 213111 21312 3131'.split()
ROLES='11211/12113 11211/12112 11211/1211111 1231/11112 1233/11112 11211/12121'.split()
SLOTS=int(os.getenv('WAVE_F',1))
LOW,HIGH=F('4.299849406471463'),F('4.311899782449943136')
c=Chart(BANS,int(os.getenv("WAVE_W",419)),int(os.getenv("WAVE_D",208)),'2.42',split=('11','12','21','111'),group='' if os.getenv('WAVE_ORDINARY') else '23')
assert c.n==(25 if os.getenv("WAVE_ORDINARY") else 32)

def summarize(path):
    with path.open('rb') as src:
        rows=src.read().splitlines()
    bind=Binding(c,rows,SLOTS)
    bands=[]
    roots={}
    for root in ROLES:
        r=list(bind.bands(*root.split('/')))
        roots[root]=dict(total_runs=len(r),cell=r[0][2]['cell'] if r else None,
                         bands=[m for a,b,m in r if a<=HIGH and b>=LOW])
        bands.extend((max(LOW,a),min(HIGH,b),root) for a,b,_ in r if a<=HIGH and b>=LOW)
    front=LOW
    gaps=[]
    for a,b,_ in sorted(bands):
        if front<a:gaps.append([front,a])
        front=max(front,b)
    if front<HIGH:gaps.append([front,HIGH])
    return dict(table=path.name,roots=roots,gaps=len(gaps),
                first_gap=[inward(gaps[0][0],False,30),inward(gaps[0][1],True,30)] if gaps else None,
                largest_gap=max(((b-a for a,b in gaps)),default=F(0)).__float__(),
                connected_to_main=not gaps, exact_closure_checked=False)
if __name__=='__main__':
    print(json.dumps(summarize(Path(sys.argv[1])),indent=2))
