"""Generate the complete starting mask of the coarse ordinary cp35 obstruction."""
from pathlib import Path
import json,sys
from hashlib import sha256
sys.path.insert(0,'research/2026-12-20-width')
from chart import Chart, UNIT, ratio_cuts
out=Path(sys.argv[1])
out.mkdir(parents=True,exist_ok=True)
ban=json.loads(Path('research/2026-12-20-width/maxima.json').read_text())['cp35']['bans']
c=Chart(tuple(ban),8,72,'1.65',memory=1)
assert c.n==78 and c.group==''
c.write(out/'chart',24)
(out/'full').write_text('0 72\n'*(2*c.n*c.n*c.width))
print(sha256((out/'chart').read_bytes()).hexdigest(),sha256((out/'full').read_bytes()).hexdigest(),
      ratio_cuts(c.width,24,c.scale)[0],UNIT)
