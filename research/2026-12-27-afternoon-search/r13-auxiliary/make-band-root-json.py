import json,sys
from pathlib import Path
p=Path(sys.argv[1]); r=json.load(open(sys.argv[2]))
cfg=Path(__file__).resolve().parent/'language.json'
roots=[dict(pair=["1122121","1211122"],row=r["row"],atom=b["normalized"][0],band_atoms=b["normalized"],guaranteed=b["physical"]) for b in r["bands"] if b["guarded"]]
(p/'roots.json').write_text(json.dumps(dict(source=str(cfg),guard_method="delta",roots=roots),indent=2)+'\n')
