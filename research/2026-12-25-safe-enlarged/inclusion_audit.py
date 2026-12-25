from live_audit import inclusion
from pathlib import Path
import json
r=[]
for a,b in [('4.235-r5','4.2369-r5'),('4.2369-r5','4.2369-r6'),('4.249-r5','4.2498-r5'),('4.2498-r5','4.2498-r6')]:
 A,B=[json.loads(Path('safe-'+x+'.json').read_text())['bans'] for x in (a,b)]
 r.append(dict(old=a,new=b,forward=inclusion(A,B),reverse=inclusion(B,A)))
print(json.dumps(r,indent=2))
