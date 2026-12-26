"""Independent exhaustive/iterative finite AND/OR closure checks."""
from pathlib import Path
import struct, subprocess, random, tempfile, itertools, re, sys,json
HEADER=struct.Struct('<7I')
def write(path,blocks,n=2,w=2,d=7):
    with open(path,'wb') as f:
        f.write(HEADER.pack(0x48475a31,n,w,d,16,8,len(blocks)))
        for r,t,ds in blocks:
            f.write(struct.pack('<3I',r,len(t),len(ds)))
            for a,b in t:f.write(struct.pack('<2I',a,b))
            for j,a,b in ds:f.write(struct.pack('<3I',j,a,b))
def atoms(r,rs):return {(r,i) for l,h in rs for i in range(l,h)}
def target(b):return atoms(b[0],b[1])
def dep(b):return {(r,i) for r,l,h in b[2] for i in range(l,h)}
def exact(bs):
    # Simultaneous monotone iteration, no reverse graph or reference counts.
    allatoms=set().union(*(target(b) for b in bs))
    history=[allatoms]
    while True:
        new=set().union(*(target(b) for b in bs if dep(b)<=history[-1]))
        assert new<=history[-1]
        if new==history[-1]:return history
        history.append(new)
def read(path):
    return {(r,i) for r,line in enumerate(Path(path).read_text().splitlines())
        for a,b in zip(*[iter(map(int,line.split()))]*2) for i in range(a,b)}
def check(exe,p,bs):
    write(p/'a.bin',bs[:len(bs)//2]);write(p/'b.bin',bs[len(bs)//2:])
    z=subprocess.run([str(exe),str(p/'out'),'same-chart',str(p/'a.bin'),str(p/'b.bin')],capture_output=True,text=True,check=True)
    h=exact(bs)
    assert int(re.search(r'FINAL .* core (\d+)',z.stdout)[1])==len(h[-1])
    for f in p.glob('out.layer*.rows'):
        t=int(f.stem.split('layer')[1]);assert read(f)==h[min(t,len(h)-1)],(bs,t)
    ranks={(int(r),int(a)):int(t) for r,a,t in map(str.split,(p/'out.rank').read_text().splitlines())}
    want={x:next((i for i,v in enumerate(h) if x not in v),0) for x in h[0]}
    assert ranks==want
    for f in p.glob('out.*'):f.unlink()
    return len(h[-1]),len(h)
rng=random.Random(20261226);exe=Path(sys.argv[1]).resolve()
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)
    # Two overlapping proofs for A: one bad, one mutually supports B.
    fixture=[(0,[(0,1)],[(8,0,1)]),(0,[(0,1)],[(1,0,1)]),(1,[(0,1)],[(0,0,1)])]
    assert check(exe,p,fixture)[0]==2
    assert check(exe,p,fixture[:1]+fixture[2:])[0]==0
    # A target interval can overlap a different alternative partially.
    assert check(exe,p,[(0,[(0,3)],[(9,0,1)]),(0,[(1,2)],[(0,1,2)])])[0]==1
    exhaustive=0
    for mask in range(1<<8):
        bs=[(r,[(0,1)],[(d,0,1)]) for k,(r,d) in enumerate(itertools.product(range(2),range(4))) if mask>>k&1]
        check(exe,p,bs);exhaustive+=1
    for _ in range(300):
        bs=[]
        for i in range(rng.randrange(1,120)):
            r=rng.randrange(10);a=rng.randrange(7);b=rng.randrange(a+1,8)
            ds=[]
            for j in range(rng.randrange(0,7)):
                t=rng.randrange(12);l=rng.randrange(7);h=rng.randrange(l+1,8);ds.append((t,l,h))
            bs.append((r,[(a,b)],sorted(ds)))
        check(exe,p,bs)
print(json.dumps(dict(exhaustive=exhaustive,random=300,alternative_fixture=3,status='pass')))
