"""Self-contained local replay of a compact exact neutral-capture sample.
Projection is supplied as data; no claim it independently reconstructs
the full exploratory checkpoint. Exact donor and target set membership
plus every local box proof are checked.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import json,sys,subprocess,struct,os
HERE=Path(__file__).resolve().parent
if len(sys.argv)>1:R=Path(sys.argv[1]).resolve()/'research'
else:R=HERE.parent
WIDTH=R/'2026-12-20-width'
sys.path.insert(0,str(WIDTH))
from chart import Chart
s=json.loads((HERE/'neutral-sample.json').read_text());hdr=s['header'];D=hdr[3]
def mask(a,b):assert 0<=a<b<=D;return ((1<<(b-a))-1)<<a
def union(r):
    v=0;old=-1
    for a,b in r:
        assert old<a;v|=mask(a,b);old=b
    return v
rows={int(i):{k:union(v)for k,v in x.items()}for i,x in s['projected_rows'].items()}
seen={};atoms=0
for x in s['blocks']:
    r=x['row'];w=union(x['target']);assert w&~rows[r]['wanted']==0 and not w&rows[r]['proved']
    assert not w&seen.get(r,0);seen[r]=seen.get(r,0)|w;atoms+=w.bit_count()
    for i,a,b in x['donors']:assert mask(a,b)&~rows[i]['wanted']==0
cfg=json.loads((WIDTH/'hazel.json').read_text())
c=Chart(tuple(cfg['bans']+['3211']),cfg['width'],cfg['grid'],cfg['scale'],
        memory=cfg.get('memory',2),split=tuple(cfg['split']),group=cfg['group'])
assert hdr==[0x48475a31,c.n,c.width,c.grid,16,8]
with TemporaryDirectory()as tmp:
    t=Path(tmp);chart=t/'chart';c.write(chart,64)
    import hashlib
    chart_sha=hashlib.sha256(chart.read_bytes()).hexdigest()
    a=chart.read_text().splitlines();n=int(a[0].split()[0])
    geometry=t/'geometry';geometry.write_text(str(n)+'\n'+'\n'.join(''.join('1'if int(x)>=0 else '0'for x in l.split()[:3])for l in a[1:n+1])+'\n')
    empty=t/'empty';empty.write_bytes(b'\n'*(2*n*n*c.width))
    pool=t/'sample.bin'
    with pool.open('wb')as f:
        f.write(struct.pack('<7I',*hdr,len(s['blocks'])))
        for x in s['blocks']:
            f.write(struct.pack('<3I',x['row'],len(x['target']),len(x['donors'])))
            for a,b in x['target']:f.write(struct.pack('<2I',a,b))
            for i,a,b in x['donors']:f.write(struct.pack('<3I',i,a,b))
    # The unchanged separately audited product checker receives only
    # the donor mask of ONE submitted capture at a time.
    for src,name in [(R/'2026-12-24-hazel-bridgeY/source/verify_product.cpp','verify_product.cpp'),
                     (R/'2026-12-25-neutral-import/source/check-imported.cpp','check-imported.cpp')]:
        (t/name).write_bytes(src.read_bytes())
    subprocess.run(['c++','-O3','-std=c++17',str(t/'check-imported.cpp'),'-o',str(t/'check')],check=True)
    r=subprocess.run([str(t/'check'),str(chart),str(empty),'16','8',str(pool),'0'],
                     env=dict(os.environ,HAZEL_GEOMETRY_MASK=str(geometry)),text=True,capture_output=True,check=True)
    lines=r.stdout.splitlines()
    assert len(lines)==len(s['blocks']) and all(q.split()[2]=='1'for q in lines),r.stderr
    print(json.dumps(dict(blocks=len(lines),target_atoms=atoms,projected_rows=len(rows),
                          new_donor_atoms=0,chart_sha256=chart_sha,replay_summary=r.stderr.strip()),indent=2))
