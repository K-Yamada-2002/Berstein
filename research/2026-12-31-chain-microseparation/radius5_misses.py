from chain_escape import *
import json
rows=[json.loads(l)for l in open('chain-grid1024.jsonl')]
for r in rows:
 if r['r']!=6:continue
 a,b=map(F,r['window']);z=scan(a,b,5)
 z['j']=r['j']; print(json.dumps(z),flush=True)
