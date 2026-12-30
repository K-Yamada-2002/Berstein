"""Generate exact marked landing obligations for the 8+8 pair using prior chart/rank files.
Proof-safety scope: candidate flags, not a soundness or closure proof.
"""
from pathlib import Path
import sys,json,time
from collections import Counter,defaultdict
from hashlib import sha256
root=Path('../reserved/research').resolve();sys.path.insert(0,str(root/'2026-12-28-escape'))
import audit_landings as a
folder=Path('../rescache/state');C=a.Chart(folder)
config=json.loads(Path('short-comparison.json').read_text())
allowed={(n,s,t,b):v for n,s,t,b,v in config['allowed'] if n<2}
test=defaultdict(list)
for n,(_,src,word) in enumerate((r['case'] for r in config['records'][:2])):
    w=tuple(map(int,word));j=src
    for s,d in enumerate(w):
        assert C.adj[j][d-1]>=0
        if s>=6:
            assert not any(k[0]==n and k[1]==s for k in allowed)
        else:
            p=len(w)-s
            for t in C.ends(j):
                if C.adj[t][d-1]<0:continue
                if s>=3 and not any((n,s,t,b) in allowed for b in range(a.N)):continue
                test[p,t].append((n,s,C.interval(t,w[s:])))
        j=C.adj[j][d-1]
# Compare old and new receiver cell sets, not exact patterns: cell overlap does not allow replay reuse.
old=defaultdict(int)
with Path('../e11/alarms').open() as f:
    active=next(f);nr=int(next(f));[next(f) for _ in range(nr)];total=int(next(f));
    for line in f:
        idx,z,side,s,n=map(int,line.split());old[idx,z,side]|=1<<max(0,n+1)
    assert total==2512758
start=time.monotonic(); counts=Counter(); shared=Counter(); rows=Counter();checks=Counter(); h=sha256();files=[]
with Path('new-flags.txt').open('wb') as out:
    for file in ('bres','lowres'):
        src=folder/file;files.append([file,sha256(src.read_bytes()).hexdigest()]);
        with src.open('rb') as f:
            for line in f:
                if file=='lowres' and not line.startswith((b'3 ',b'4 ')):continue
                p,idx,*band=map(int,line.split());g,b=divmod(idx,a.W);i,j=divmod(g//2,a.N);r=C.ratio[b:b+2]
                for side,(t,other) in enumerate(((i,j),(j,i))):
                    for n,s,tail in test.get((p,t),()):
                        if s>=3:
                            u=allowed.get((n,s,t,other),0)
                            if (u*a.Q<r[0]*a.U if side else u*r[1]<a.Q*a.U):continue
                        opp=C.partner(other,0 if side else g%2)
                        nrow=0
                        for l,h0 in zip(band[::2],band[1::2]):
                            for z in range(l,h0):
                                checks[n,s]+=1
                                if a.feasible(r,side,g%2,tail,opp,z):
                                    v=f'{idx} {z} {side} {s} {n}\n'.encode();out.write(v);h.update(v)
                                    nrow+=1;counts[n,s]+=1
                                    if old.get((idx,z,side),0):shared[n,s]+=1
                        rows[n,s]+=bool(nrow)

print(json.dumps(dict(files=files,tests=len(test),flags=sum(counts.values()),counts={str(k):v for k,v in sorted(counts.items())},checks={str(k):v for k,v in sorted(checks.items())},shared={str(k):v for k,v in sorted(shared.items())},rows={str(k):v for k,v in sorted(rows.items())},sha256=h.hexdigest(),wall=time.monotonic()-start),indent=2))
