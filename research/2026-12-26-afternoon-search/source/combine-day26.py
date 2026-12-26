"""Select non-overlapping exact local proposals; all selected proofs must be replayed."""
from pathlib import Path
import struct,sys,json,hashlib,os
from collections import defaultdict
U=struct.Struct('<I'); H=struct.Struct('<7I'); B=struct.Struct('<3I')
ROOT=int(os.getenv("POOL_ROOT","60729")); RA=int(os.getenv("POOL_ROOT_LO","81")); RB=int(os.getenv("POOL_ROOT_HI","82"))
def read(path):
    data=Path(path).read_bytes();head=H.unpack_from(data)
    assert head[0]==0x48475a31 and head[3]<=256
    pos=28
    for i in range(head[-1]):
        r,nt,nd=B.unpack_from(data,pos);pos+=12
        assert 0<=r<2*head[1]**2*head[2] and nt>0 and nd>=0
        tr=[struct.unpack_from('<2I',data,pos+8*j) for j in range(nt)];pos+=8*nt
        dep=[B.unpack_from(data,pos+12*j) for j in range(nd)];pos+=12*nd
        for a,b in tr: assert 0<=a<b<=head[3]
        for j,a,b in dep: assert 0<=j<2*head[1]**2*head[2] and 0<=a<b<=head[3]
        yield r,tr,dep
    assert pos==len(data)
def mask(a,b):return ((1<<(b-a))-1)<<a
def ranges(x):
    while x:
        lo=(x&-x).bit_length()-1
        t=x>>lo; length=(t^(t+1)).bit_length()-1
        hi=lo+length
        yield lo,hi
        x^=mask(lo,hi)
def collect(tr):return sum(mask(a,b) for a,b in tr) # ranges disjoint by input contract
seed,out,*pools=sys.argv[1:]
head=H.unpack_from(Path(seed).read_bytes())
W=defaultdict(int);P=defaultdict(int);C=defaultdict(int)
W[ROOT]=mask(RA,RB)
for r,tr,ds in read(seed):
    x=collect(tr);assert not P[r]&x;P[r]|=x;W[r]|=x
    prev=-1
    for j,a,b in ds:
        W[j]|=mask(a,b)
        if j!=prev:C[j]+=1;prev=j
missing={r:x&~P[r] for r,x in W.items() if x&~P[r]}
rank=sorted(missing,key=lambda r:(missing[r].bit_count()*max(1,C[r]),r),reverse=True)
top512=set(rank[:512]);top128=set(rank[:128]);top19=set(rank[:19]);top1024=set(rank[:1024])
M0=sum(x.bit_count() for x in missing.values())
if os.getenv('EXPECTED_MISSING'):assert M0==int(os.getenv('EXPECTED_MISSING')),M0
def stat(x,sel=None):return sum(v.bit_count() for k,v in x.items() if sel is None or k in sel)
allblocks=[];proofs={}
for path in pools:
    header=H.unpack_from(Path(path).read_bytes());assert header[:6]==head[:6]
    G=defaultdict(int);total_new=defaultdict(int);parts=0
    for r,tr,ds in read(path):
        x=collect(tr);assert x and x&~missing.get(r,0)==0
        assert not G[r]&x;G[r]|=x;parts+=1
        deps=defaultdict(int)
        for j,a,b in ds:deps[j]|=mask(a,b)
        cost=sum((v&~W[j]).bit_count() for j,v in deps.items())
        pending=sum((v&~P[j]).bit_count() for j,v in deps.items())
        volume=sum(v.bit_count() for v in deps.values())
        assert 2*cost<=x.bit_count()
        for j,v in deps.items():total_new[j]|=v&~W[j]
        allblocks.append((cost!=0, pending/x.bit_count(), volume/x.bit_count(),cost, -x.bit_count(),r,x,ds,path))
    proofs[path]=G
    print(json.dumps(dict(pool=path,blocks=parts,gain=stat(G),gain_first19=stat(G,top19),gain_first128=stat(G,top128),gain_first512=stat(G,top512),gain_first1024=stat(G,top1024),new_union=stat(total_new))),flush=True)
# Greedy choice only. All primary neutral gains are retained; partial targets
# get the identical donor list, which must independently replay.
capt=defaultdict(int);costs=defaultdict(int);sel=[];source=defaultdict(int)
for _,_,_,cost,_,r,x,ds,path in sorted(allblocks):
    x&=~capt[r];g=x.bit_count()
    if not g:continue
    deps=defaultdict(int)
    for j,a,b in ds:deps[j]|=mask(a,b)
    new=sum((v&~W[j]&~costs[j]).bit_count() for j,v in deps.items())
    if 2*new>g:continue
    capt[r]|=x
    for j,v in deps.items():costs[j]|=v&~W[j]
    tr=list(ranges(x));sel.append((r,tr,ds));source[path]+=g
with open(out,'wb') as f:
    f.write(H.pack(*head[:6],len(sel)))
    for r,tr,ds in sel:
        f.write(B.pack(r,len(tr),len(ds)))
        for a,b in tr:f.write(struct.pack('<2I',a,b))
        for j,a,b in ds:f.write(B.pack(j,a,b))
print(json.dumps(dict(missing_before=M0,gain=stat(capt),new=stat(costs),projected_missing=M0-stat(capt)+stat(costs),chosen_blocks=len(sel),source_gain=source,sha256=hashlib.sha256(Path(out).read_bytes()).hexdigest())),flush=True)
