"""Add the two explicit B* bridge atoms to the generator's ranked list."""
from pathlib import Path
import json,sys
p=Path(sys.argv[1])/'roots.json';m=json.load(open(p))
r=next(x for x in m['roots'] if x['row']==35614 and x['atom']==26)
for a,lo,hi in [(23,'4.3117996215651588557232032813072','4.3118014717929575536570213540294'),(24,'4.3118014717929575536570213540295','4.3118033220207562515908394267516')]:
 q=dict(r);q.update(atom=a,guaranteed=[lo,hi],lo=float(lo),hi=float(hi))
 m['roots'].append(q)
p.write_text(json.dumps(m,indent=2)+'\n')
