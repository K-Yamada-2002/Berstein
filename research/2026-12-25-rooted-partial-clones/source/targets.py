from pathlib import Path
import json,sys
from collections import defaultdict
m=json.loads(Path('map.json').read_text());N=m['old_states'];W=m['W'];K=m['new_states'];old=m['old'];cl=defaultdict(list)
for i,j in enumerate(old):cl[j].append(i)
with open(sys.argv[1])as f,open('targets.txt','w')as g,open('target-map.tsv','w')as h:
 for l in f:
  r,a=map(int,l.split()[:2]);z,k=divmod(r,W);i,j=divmod(z//2,N)
  for x in cl[i]:
   for y in cl[j]:
    t=(2*(x*K+y)+z%2)*W+k
    print(t,a,file=g);print(r,a,t,a,file=h)
