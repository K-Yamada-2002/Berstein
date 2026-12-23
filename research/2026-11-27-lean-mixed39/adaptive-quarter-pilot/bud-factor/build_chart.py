import sys,json,lzma
from pathlib import Path
p=(Path(sys.argv[1]).resolve()/'research/2026-12-20-width')
sys.path.insert(0,str(p)); from chart import Chart
c=json.loads((p/'bud.json').read_text())
chart=Chart(tuple(c['bans']),c['width'],c['grid'],c['scale'],memory=c['memory'],group=c['group'])
chart.write(Path('chart'),c['ratio_parts'])
Path('rows').write_bytes(lzma.decompress((p/'bud.txt.xz').read_bytes()))
print(chart.reps,chart.edges,chart.shapes)
