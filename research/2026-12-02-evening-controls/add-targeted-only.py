from pathlib import Path
import sys
s='import os\n'+Path(sys.argv[1]).read_text()
p=s.index(' factors=')
s=s[:p]+''' original_ext=list(ext)
 extra=[tuple(pair) for pair in json.loads(Path(os.environ["TARGETED_PAIRS"]).read_text())]
 assert all(len(u)+len(v)>0 and all(c in S for c in u+v) for u,v in extra)
 for u,v in extra:
  for w in (u,v):
   if w not in ext:ext.append(w)
  q=(ext.index(u),ext.index(v),0)
  if q not in pairs:pairs.append(q)
'''+s[p:]
s=s.replace('tags=len(factors),shape_steps=steps','tags=len(factors),targeted_pairs=extra,original_extensions=original_ext,shape_steps=steps')
Path(sys.argv[2]).write_text(s)
