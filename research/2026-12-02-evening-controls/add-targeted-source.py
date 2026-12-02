from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
s='import os\n'+s
p=s.index(' ext=list(dict.fromkeys(ext))')
s=s[:p]+''' extra=[tuple(pair) for pair in json.loads(Path(os.environ["TARGETED_PAIRS"]).read_text())]
 assert all(len(u)+len(v)>0 and all(c in S for c in u+v) for u,v in extra)
 for u,v in extra:ext.extend([u,v])
'''+s[p:]
point=s.index(' factors=')
s=s[:point]+''' for u,v in extra:
  q=(ext.index(u),ext.index(v),0)
  if q not in pairs:pairs.append(q)
'''+s[point:]
s=s.replace('tags=len(factors),shape_steps=steps','tags=len(factors),targeted_pairs=extra,shape_steps=steps')
Path(sys.argv[2]).write_text(s)
