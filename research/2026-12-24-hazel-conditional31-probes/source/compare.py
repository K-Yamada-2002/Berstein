from collections import defaultdict
import json
pairs=[list(map(int,l.split()))for l in open('mapping.txt')]
out={}
for n in ('oldonly','withnew'):
 y=[int(l.split()[2])for l in open('Y58-'+n+'.txt')]
 x=[int(l.split()[2])for l in open('Y70-'+n+'.txt')]
 assert len(x)==len(pairs)
 d=defaultdict(list)
 for (k,r,a),ok in zip(pairs,x):d[k].append(ok)
 allpass=[min(d[i])for i in range(len(y))];anypass=[max(d[i])for i in range(len(y))]
 out[n]=dict(tests=len(x),accepted_Y58=sum(y),Y70_all_clones=sum(allpass),Y70_any_clone=sum(anypass),old_pass_lost=sum(a and not b for a,b in zip(y,allpass)),old_fails_recovered_all=sum(not a and b for a,b in zip(y,allpass)))
print(json.dumps(out,indent=2))
