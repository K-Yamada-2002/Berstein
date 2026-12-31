"""Find maximal safe next-digit omissions with optional trigger contexts
retained or removed. For each fixed optional-context choice, monotonicity
rules out any combination containing an individually unsafe omission.
If their union is safe it is the unique maximal safe choice.
A failed union is reported as a tradeoff diagnostic, not a classification."""
from pathlib import Path
import json
src=Path('post-context-guard.py').read_text()
exec(src[:src.index('R=[run(set())]')])
families=[]
for optional in ([30],[31],[30,31]):
    base=[(i,'211312112')for i in sorted(S+optional)]+[(i,'121311231')for i in T]
    options=[(i,w,d)for i,w in base for d in '123']
    elementary=[run({o})for o in options]
    safe={o for o,r in zip(options,elementary)if r['H2']<=0}
    union=run(safe)
    families.append(dict(optional_sources=optional,elementary=elementary,union=union,
         union_safe_by_rational_strictness=union['H2']<0,need_exact_tie=union['H2']==0,
         single_safe=len(safe),unsafe=len(options)-len(safe)))
print(json.dumps(dict(families=families,scope='guard comparison; a union that fails requires further analysis'),indent=2))
