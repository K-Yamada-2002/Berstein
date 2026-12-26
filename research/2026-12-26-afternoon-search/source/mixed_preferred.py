"""Discovery hints only: transport local target masks via unique Hazel state labels."""
from pathlib import Path
from collections import defaultdict
import struct,json,sys
D=208;N=42;W=419
def load_mapping(path):
    mp=json.load(open(path));assert len(mp)==N and all(len(x)==1 for x in mp.values())
    d={int(k):v[0] for k,v in mp.items()};assert len(set(d.values()))==N
    return d,{v:k for k,v in d.items()}
def mask(a,b):return ((1<<(b-a))-1)<<a
def get(path):
    b=Path(path).read_bytes();h=struct.unpack_from('<7I',b);assert h[:6]==(0x48475a31,N,W,D,16,8)
    p=28;out=defaultdict(int)
    for _ in range(h[-1]):
        r,nt,nd=struct.unpack_from('<3I',b,p);p+=12
        for j in range(nt):
            a,c=struct.unpack_from('<2I',b,p);p+=8;assert not out[r]&mask(a,c);out[r]|=mask(a,c)
        p+=12*nd
    assert p==len(b);return out
def norm(p,mp):
    z={}
    for r,x in p.items():
        g,k=divmod(r,W);a,b=divmod(g//2,N)
        key=(mp[a],mp[b],g%2,k);assert key not in z;z[key]=x
    return z
def runs(x):
    a=[]
    while x:
        l=(x&-x).bit_length()-1;t=x>>l;h=l+(t^(t+1)).bit_length()-1
        a.extend((l,h));x^=mask(l,h)
    return ' '.join(map(str,a))
A,ia=load_mapping('short3211/mapping.json');B,ib=load_mapping('short21123/mapping.json')
assert set(ia)==set(ib)
a=norm(get('short3211/day26-second-grafted.bin'),A);b=norm(get('short21123/day26-supported-checkpoint.bin'),B)
keys=set(a)|set(b);inter={k:a.get(k,0)&b.get(k,0)for k in keys};inter={k:x for k,x in inter.items()if x}
union={k:a.get(k,0)|b.get(k,0)for k in keys}
print(json.dumps(dict(a_atoms=sum(x.bit_count()for x in a.values()),b_atoms=sum(x.bit_count()for x in b.values()),union=sum(x.bit_count()for x in union.values()),intersection=sum(x.bit_count()for x in inter.values()),intersection_rows=len(inter),union_rows=len(union))),flush=True)
for name,m1,m2 in [('mixedAB',ia,ib),('mixedBA',ib,ia)]:
 for label,maskset in [('union',union),('intersection',inter)]:
    out={}
    for (a,b,par,k),x in maskset.items():
        for i,j in [(m1[a],N+m2[b]),(N+m2[a],m1[b])]:
            r=(2*(i*2*N+j)+par)*W+k;assert r not in out;out[r]=runs(x)
    with open(f'{name}/preferred-{label}.rows','w')as f:
        for i in range(2*(2*N)**2*W):f.write(out.get(i,'')+'\n')
    print(name,label,'rows',len(out),'atoms',2*sum(x.bit_count()for x in maskset.values()))
