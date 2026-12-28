import sys,json,itertools
from screen import BASE,A,legal,calc,F
pool=[]
for k in range(3,6):
 for w in map(''.join,itertools.product(A,repeat=k)):
  if '3' not in w or not legal(w,BASE):continue
  c=calc(BASE+(w,))
  if c and c[0]<4.3771958:pool.append((c[0],c[1],w))
print('single reducing',len(pool),sorted(pool)[:30],flush=True)
# Include all nonredundant length 3/4 candidates: a relaxation that misses
# a periodic maximum alone can still remove the next one after first ban.
all_short=[w for k in (3,4) for w in map(''.join,itertools.product(A,repeat=k)) if '3' in w and legal(w,BASE)]
cand=[]
for a,b in itertools.combinations(sorted(set(all_short+[w for _,_,w in pool])),2):
 if a in b or b in a:continue
 z=calc(BASE+(a,b))
 if z and z[0]<4.31178:cand.append((z[0],z[1],z[2],a,b))
print('pair screen',len(cand),flush=True)
selected=[]
for x in sorted(cand,key=lambda q:(-q[1],q[2],-q[0]))[:100]:
 z=calc(BASE+x[3:],True)
 if z and F(z['guard_upper'])<F('4.311774303383078314'):
  z['entropy_proxy']=x[1];selected.append(z)
print([(z['bans'][3:],z['decimal'],z['entropy_proxy']) for z in selected[:35]],flush=True)
open('pairs.json','w').write(json.dumps(dict(screened=len(cand),selected=selected),indent=2)+'\n')
