import json
from pathlib import Path
M=json.loads(Path('../work/candidate.json').read_text()); E=M['ext']
W='3132312121311131212132313'
P=[W[:i]for i in range(len(W))]
critical={W[:-1],W[:-2]}
def st(w):return next(p for p in reversed(P) if w.endswith(p))
X=set()
for p in set(P)-critical:
 for e in E:
  if W in p+e or st(p+e)not in critical:continue
  for d in '123':
   if W in p+e+d or st(p+e+d)in critical:continue
   X.add(e+d)
print(json.dumps(sorted(X-set(E),key=lambda a:(len(a),a))))
