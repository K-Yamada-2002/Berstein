from pathlib import Path
from fractions import Fraction as F
from collections import deque
from hashlib import sha256
import sys,json,itertools
p=Path('../../guard22/research/2026-12-20-width').resolve();sys.path.insert(0,str(p))
from chart import Chart, digits
from verify import Binding
cfg=json.load(open(p/'hazel.json'))
def create(bans,width=419,grid=208):
    return Chart(tuple(cfg['bans']+bans),width,grid,cfg['scale'],
                 split=tuple(cfg['split']),memory=cfg.get('memory',2),group='23')
old=create([])
# Three new families; no external graph needed. Check product from
# actual prefixes, not from arbitrary unmarked empty configurations.
specs=[('short3211',['3211'],[(20,1)],'4.311667686667998'),
       ('short21123',['21123','31123'],[(15,3)],'4.311667686667998'),
       ('shortboth',['3211','21123','31123'],[(20,1),(15,3)],'4.308678206232857')]
for name,bans,blocked,cap in specs:
    d=Path(name);d.mkdir(exist_ok=True)
    c=create(bans)
    c.write(d/'chart',64)
    count=2*c.n*c.n*c.width
    full=f'0 {c.grid}'
    rows=[full]*count;bind=Binding(c,rows)
    roots=[]
    for pair in cfg['roots']:
        try:
            l,h,data=next(bind.bands(*pair))
        except (KeyError,AssertionError,TypeError,StopIteration):continue
        # exact old-graph projection of every reachable actual tail
        queue=deque((old.index[old.key(digits(w))],c.index[c.key(digits(w))])for w in pair)
        seen=set();good=True
        while queue:
            i,j=queue.popleft()
            if (i,j)in seen:continue
            seen.add((i,j))
            for a,k in enumerate(c.edges[j],1):
                if k<0:continue
                if old.edges[i][a-1]<0 or (i,a)in blocked:
                    good=False;break
                queue.append((old.edges[i][a-1],k))
            if not good:break
        rec=dict(pair=pair,full=data,old_projection=good,n_pairs=len(seen))
        # find all root cells lying at heights between cap+eps and previous left.
        if good:
            found=[]
            for a in range(c.grid):
                rows[data['cell']]=f'{a} {a+1}'
                lo,hi,s=next(bind.bands(*pair))
                if hi>F(cap) and lo<F('4.31180159050316831821970'):found.append((a,lo,hi))
            rows[data['cell']]=full
            if found:
                # Prefer contiguous 2 or 3 atoms entirely below the old left.
                good2=[(a,lo,hi)for a,lo,hi in found if lo>=F(cap) and hi<=F('4.31180159050316831821970')]
                rec['atoms']=[dict(a=a,lo=str(float(lo)),hi=str(float(hi)))for a,lo,hi in good2]
        roots.append(rec)
    (d/'roots.json').write_text(json.dumps(dict(name=name,bans=bans,cap=cap,n=c.n,rows=count,roots=roots,chart_sha=sha256((d/'chart').read_bytes()).hexdigest()),indent=2)+'\n')
    with (d/'rows').open('w')as f:
        for _ in range(count):f.write(full+'\n')
    print(name,c.n,count,[(r['pair'],r['old_projection'],len(r.get('atoms',[])),r['full']['cell'],r['full']['guaranteed'])for r in roots],flush=True)
