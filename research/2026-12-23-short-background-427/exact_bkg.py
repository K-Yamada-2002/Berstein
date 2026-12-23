import sys
from pathlib import Path
B=next(q for q in Path(__file__).resolve().parents if (q/'research/2026-12-20-width').is_dir())/'research'/'2026-12-20-width'
sys.path.insert(0,str(B))
from maxima import maximum
import json
for w in sys.argv[1:]:
 p=Path(w);bans=tuple(p.read_text().split())
 try: print(json.dumps(maximum(bans)),flush=True)
 except Exception as e: print(type(e),e,flush=True)
