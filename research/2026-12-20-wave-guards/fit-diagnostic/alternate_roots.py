"""Search all short physical entrances in this same chart (candidate only)."""
from fractions import Fraction as F
from itertools import product
from functools import cache
from pathlib import Path
from bisect import bisect_right
import subprocess,sys,json
from inspect_wave import c,LOW,HIGH,ROLES,SLOTS
from chart import cf_matrix,ratio_cuts,UNIT,digits
from verify import Binding,inward

@cache
def physical(w):
    p=digits(w)
    if c.lg.scan(p) is None:return False
    i=c.index.get(c.key(p))
    if i is None:return False
    _,_,d,r=cf_matrix(p)
    lo,hi=c.shapes[i]
    return lo*d<=r*UNIT<=hi*d
cuts=ratio_cuts(c.width,1,c.scale)
path=Path(sys.argv[1])
bind=Binding(c,path.read_bytes().splitlines(),SLOTS)
words={i:[] for i in range(4,8)}
for n in words:
    for v in product('123',repeat=n):
        w=''.join(v)
        if physical(w):words[n].append((w,bind.side(w)))
candidates=0
bands=[]
def legal_bands(w,v):
    return bind.bands(w,v)
for i,j in ((i,j) for i in words for j in words if i<=j):
    for (w,A),(v,B) in product(words[i],words[j]):
        if i==j and v<w:continue
        if A[2][1]+B[2][1]+3>=HIGH or A[3][0]+B[3][0]+3<=LOW:continue
        if B[4][0]>A[4][0]:A,B=B,A;w,v=v,w
        lo,hi=(F(1),F(1)) if w==v else (B[4][0]/A[4][1],B[4][1]/A[4][0])
        if not F(cuts[0],UNIT)<=lo<=hi<=1:continue
        k=bisect_right(cuts,UNIT*lo)-1
        if lo==hi==1:k-=1
        if hi*UNIT>cuts[k+1]:continue
        candidates+=1
        bands.extend((a,b,(w,v),info) for a,b,info in legal_bands(w,v) if b>LOW and a<HIGH)
def trace(bands,require=None):
    front=LOW
    chain=[]
    while front<HIGH:
        options=sorted((z for z in bands if z[0]<=front<z[1]),key=lambda z:z[1],reverse=True)
        choice=next((z for z in options if require is None or require(z[2])),None)
        if choice is None:break
        lo,front,words,info=choice
        chain.append(info)
    return dict(reaches=inward(front,False,30),chain=chain,complete=front>=HIGH)
guard_path=Path('research/2026-12-04-finite-guard/finite-guard.py')
@cache
def py_guard(words):
    p=subprocess.run([sys.executable,'-B','-S',str(guard_path),str(LOW),'24','/'.join(words),
                    ','.join(c.bans)],text=True,capture_output=True)
    if p.returncode not in [0,1]: raise RuntimeError(p.stderr)
    return json.loads(p.stdout)['passed']
geometric=trace(bands)
print(json.dumps(dict(rows=path.name,candidates=candidates,bands=len(bands),no_guard=geometric,
                common_guard=trace(bands,py_guard),closure=False),indent=2))
