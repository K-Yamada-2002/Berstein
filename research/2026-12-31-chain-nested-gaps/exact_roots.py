from roots import roots
from q3 import Q3,hull
from fractions import Fraction as F
import json
D=json.loads(open('random-probes.jsonl').read().splitlines()[-1]); q=F(D['q']);t=Q3(q-3)
results=[];nearestL=[];nearestR=[]
for rt in roots:
 stack=[rt];b=a=n=0;left=right=None
 while stack:
  u,v=stack.pop();n+=1;x,y=hull(u);z,h=hull(v);mn=x+z;mx=y+h
  if mx<t:
   a+=1
   if left is None or mx>left[0]:left=(mx,u,v)
   continue
  if mn>t:
   b+=1
   if right is None or mn<right[0]:right=(mn,u,v)
   continue
  assert n<50000 and max(len(u),len(v))<120
  if y-x>=h-z:stack.extend((u+c,v)for c in '12')
  else:stack.extend((u,v+c)for c in '12')
 def end(record,side):
  z,u,v=record;z+=Q3(F(3))
  def loop(w):
   return '12' if (len(w)%2==0)==(side=='max') else '21'
  return dict(exact=z.exact(),decimal=z.dec(),outward=[u,v],periods=[loop(u),loop(v)])
 results.append(dict(root=list(rt),visited=n,below=a,above=b,left=end(left,'max'),right=end(right,'min'),width=(right[0]-left[0]).dec()))
 nearestL.append(left[0]);nearestR.append(right[0])
i=max(range(2),key=lambda i:nearestL[i]);j=min(range(2),key=lambda i:nearestR[i]);L=nearestL[i];R=nearestR[j]
assert L<t<R
print(json.dumps(dict(probe=str(q),roots=results,union_gap=dict(left=results[i]['left'],right=results[j]['right'],root_indices=[i,j],width=(R-L).dec())),indent=2))
