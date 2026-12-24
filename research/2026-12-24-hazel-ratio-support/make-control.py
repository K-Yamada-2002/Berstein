"""Recreate known Bud/Petal chart and exact certificate input."""
from pathlib import Path
import json,hashlib,lzma,sys
base=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(base))
from chart import Chart
for name in ('bud','petal'):
    c=json.loads((base/(name+'.json')).read_text())
    raw=(base/(name+'.txt.xz')).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==c['sha256']
    ch=Chart(tuple(c['bans']),c['width'],c['grid'],c['scale'],memory=c.get('memory',2),split=tuple(c.get('split',[])),group=c['group'])
    ch.write(Path(name+'.chart'),c['ratio_parts'])
    Path(name+'.rows').write_bytes(lzma.decompress(raw))
    a=Path(name+'.chart').read_text().splitlines()
    n=int(a[0].split()[0])
    Path(name+'.geometry').write_text(str(n)+'\n'+'\n'.join(''.join('1'if int(x)>=0 else '0' for x in l.split()[:3])for l in a[1:n+1])+'\n')
    Path(name+'.shape').write_text(f'{n} 16\n'+'1111111111111111\n'*n)
