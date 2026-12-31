import json,sys
from pathlib import Path
for f in sys.argv[1:]:
 a=json.load(open(f));assert all(x['safe'] for x in a);seen={tuple(x['edges']):x for x in a};maximal=[x for M,x in seen.items() if not any(set(M)<set(N) for N in seen)]; print(f,len(maximal),[(x['mask'],x['live'])for x in maximal]);json.dump(maximal,open(f.replace('verify-','maximal-'),'w'),indent=2)
