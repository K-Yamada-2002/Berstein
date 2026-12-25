import re,json
from pathlib import Path
out={}
for name in ('seed','base','live'):
 s=Path(name+'.log').read_text().splitlines();out[name]=[re.sub(r' (?:elapsed|seconds) [0-9.e+-]+$','',v)for v in s if v.startswith(('CAPPED','CLOSED','ROOT RUN','WANTED_RELINK','RESTORE'))]
print(json.dumps(out,indent=2))
