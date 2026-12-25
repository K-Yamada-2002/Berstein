import sys,json
from pathlib import Path
from collections import defaultdict,deque
p=Path('../../guard22/research/2026-12-20-width').resolve();sys.path.insert(0,str(p))
from chart import Chart,digits
cfg=json.load(open(p/'hazel.json'))
def create(bans):
    return Chart(tuple(cfg['bans']+bans),cfg['width'],cfg['grid'],cfg['scale'],
                 split=tuple(cfg['split']),memory=cfg.get('memory',2),group='23')
old=create([]);raw=Path('../state/rows').read_text().splitlines()
assert len(raw)==2*old.n*old.n*old.width
for name,bans in [('short3211',['3211']),('short21123',['21123','31123']),('shortboth',['3211','21123','31123'])]:
    c=create(bans);queue=deque((old.index[old.key(digits(w))],c.index[c.key(digits(w))])for w in ['111111','1231'])
    seen=set();match=defaultdict(set)
    while queue:
        i,j=queue.popleft()
        if (i,j)in seen:continue
        seen.add((i,j));match[j].add(i)
        for a,k in enumerate(c.edges[j]):
            if k>=0:
                assert old.edges[i][a]>=0
                queue.append((old.edges[i][a],k))
    for j,k in enumerate(c.partial[:len(c.reps)]):
        if k>=0:
            for i in match[j]:
                match[k].add(old.partial[i] if old.partial[i]>=0 else i)
    assert all(match[i]for i in range(c.n))
    def union_rows(lines):
        ranges=[]
        for line in lines:
            a=list(map(int,line.split()));ranges.extend(zip(a[::2],a[1::2]))
        out=[]
        for a,b in sorted(ranges):
            if not out or a>out[-1][1]:out.append([a,b])
            else:out[-1][1]=max(out[-1][1],b)
        return ' '.join(str(x)for a in out for x in a)
    W=c.width
    with open(name+'/preferred.rows','w')as f:
        for i in range(c.n):
            for j in range(c.n):
                for flip in (0,1):
                    opts=[(2*(a*old.n+b)+flip)*W for a in match[i] for b in match[j]]
                    if len(opts)==1:
                        f.write('\n'.join(raw[opts[0]:opts[0]+W])+'\n')
                    else:
                        for k in range(W):f.write(union_rows(raw[o+k]for o in opts)+'\n')
    print(name,'max ambiguity',max(map(len,match.values())),'mapped',len(match),flush=True)
    (Path(name)/'mapping.json').write_text(json.dumps({i:sorted(v)for i,v in match.items()},indent=2)+'\n')
