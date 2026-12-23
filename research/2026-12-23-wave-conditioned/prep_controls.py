from pathlib import Path
import sys, json,lzma
d=Path("research/2026-12-20-width")
sys.path.insert(0,str(d.resolve()))
from chart import Chart
w=Path(sys.argv[1]);w.mkdir(exist_ok=True)
for name in ('petal','spur','mix','hazel'):
  cfg=json.loads((d/(name+'.json')).read_text())
  c=Chart(cfg['bans'],cfg['width'],cfg['grid'],cfg['scale'],memory=cfg.get('memory',2),split=cfg.get('split',()),group=cfg.get('group',''))
  c.write(w/(name+'.chart'),cfg['ratio_parts'])
  (w/(name+'.rows')).write_bytes(lzma.decompress((d/(name+'.txt.xz')).read_bytes()))
  if name=='petal':
      for T in (4,8,12,16):
          c.write(w/("petal.chart"+str(T)),T)
