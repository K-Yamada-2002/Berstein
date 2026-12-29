"""Backtrack *choices*, not move depth; cover holes of fixed greedy horizon."""
from old_multi_lib import *
p=next(x for x in json.load(open(sys.argv[3])) if x['row']==429 and x['atom']==56)
row=p['row'];w,v=p['stem'];lo,hi=map(F,p['entrance']);i=row//K//W//2//N;j=row//K//W//2%N
stages=json.load(open(sys.argv[6]));goal=int(sys.argv[7]);previous=stages[goal-1]['pieces']
def minus(I,J):
 out=[]
 for a,b in I:
  x=a
  for l,h in sorted(J):
   if h<x or l>b:continue
   if l>x:out.append((x,min(l,b)))
   x=max(x,h)
   if x>=b:break
  if x<b:out.append((x,b))
 return out
def walk(stems,states,a,b,horizon,budget):
 global n_calls,n_moves
 n_calls+=1
 if horizon==0:return [(a,b,[])]
 if n_moves>budget:return []
 w,v=stems;i,j=states
 # Fixed move cap; enumerate all candidates, even if shallower depth already covers.
 ss,_,n=enumerate_moves(w,v,i,j,a,b,int(sys.argv[4]));n_moves+=n
 left=[(a,b)];accepted=[]
 for L,H,u,vv,s,t,rid,k,l,d in sorted(ss,key=lambda s:(s[1]-s[0],-s[-1]),reverse=True):
  for x,y in list(left):
   x,y=max(x,L),min(y,H)
   if x>=y:continue
   if n_moves>budget:break
   for P,Q,tail in walk((w+u,v+vv),(s,t),x,y,horizon-1,budget):
    accepted.append((P,Q,[[u,vv,s,t,rid,k,l]]+tail))
   left=minus([(a,b)],[(x,y) for x,y,_ in accepted])
  if not left or n_moves>budget:break
 return accepted
# Extend existing horizon paths with targeted backtracking across their missing bands.
need=minus([(lo,hi)],[(F(x[0]),F(x[1])) for x in previous]);repaired=[];n_moves=n_calls=0
if len(sys.argv)>9:
 old=json.load(open(sys.argv[9]));assert old['goal']==goal
 repaired=[(F(a),F(b),path) for a,b,path in old['repaired']];n_moves=old['pairs'];n_calls=old['calls']
for a,b in minus(need,[(x,y) for x,y,*_ in repaired]):
 print('GAP',float(a),float(b),float(b-a),file=sys.stderr,flush=True)
 for depth in range(1,goal+1):
  base=stages[goal-depth-1]['pieces'] if goal>depth else [[str(lo),str(hi),w,v,i,j,[]]]
  remaining=minus([(a,b)],[(x,y) for x,y,*_ in repaired])
  if not remaining:break
  for L,H,u,vv,s,t,path in base:
   for x,y in remaining:
    x=max(x,F(L));y=min(y,F(H))
    if x>=y:continue
    for P,Q,tail in walk((u,vv),(s,t),x,y,depth,int(sys.argv[8])):
     repaired.append((P,Q,path+tail))
  print('BACKTRACK',depth,'remaining',[(float(y-x)) for x,y in minus([(a,b)],[(x,y) for x,y,*_ in repaired])],'calls',n_calls,'pairs',n_moves,file=sys.stderr,flush=True)
  if n_moves>int(sys.argv[8]):break
print(json.dumps(dict(goal=goal,fixed_depth=int(sys.argv[4]),calls=n_calls,pairs=n_moves,original_gaps=[[str(x),str(y)] for x,y in need],repaired=[[str(a),str(b),path] for a,b,path in repaired],remaining=[[str(a),str(b)] for a,b in minus(need,[(x,y) for x,y,*_ in repaired])]),indent=2))
