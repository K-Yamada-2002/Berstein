import json,lzma,sys
from pathlib import Path
d=Path('research/2026-12-20-width')
sys.path.insert(0,str(d))
from chart import Chart
out=Path(sys.argv[1]);out.mkdir(exist_ok=False)
for name in ["bud","hazel"]:
 cfg=json.loads((d/(name+".json")).read_text())
 c=Chart(tuple(cfg['bans']),cfg['width'],cfg['grid'],cfg['scale'],memory=cfg.get('memory',2),split=tuple(cfg.get('split',())),group=cfg['group'])
 p=out/name;p.mkdir();c.write(p/'chart',cfg['ratio_parts']);(p/'rows').write_bytes(lzma.decompress((d/(name+'.txt.xz')).read_bytes()))
