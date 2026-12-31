from itertools import product
import json
W=[''.join(w)for w in product('123',repeat=5)]
out=[]
for T,R in [('4.2',4),('4.25',5)]:
 old=json.load(open(f'maximal-4-{R}-{T}.json'));new=json.load(open(f'refined-all-5-{T}.json'))['final']
 for a in old:
  A=set(a['edges']);E={w for w in W if w[:4]in A and w[1:]in A};cnt=[]
  for b in new:
   B=set(b['edges'])
   if E<=B:cnt.append(dict(mask=b['mask'],added=len(B-E),witness=next(iter(sorted(B-E)),None)))
  assert cnt
  out.append(dict(T=T,oldmask=a['mask'],old5blocks=len(E),containers=cnt))
print(json.dumps(out,indent=2))
