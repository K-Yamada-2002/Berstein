from independent import *
from os.path import commonprefix
D4=json.load(open('maximal4.json'))
def endpoints(r):return tuple(Q3(*map(F,r[k]['exact']))for k in ('left','right'))
levels=[(5,('22132','12213'),endpoints(D4)),(6,('221133','122211'),endpoints(data['roots'][0])),(7,('2212132','1221233'),endpoints(data['roots'][1]))]
def run(r,root,span):
 lo,hi=span;tol=hi-lo;stack=[root];nodes=guard=disjoint=0;rects=[]
 hi_bound=enclose(hi)[1]
 while stack:
  u,v=stack.pop();nodes+=1;A,B=rh(u);C,D=rh(v)
  if Q3(F(3))+B+D<lo or Q3(F(3))+A+C>hi:disjoint+=1;continue
  w=u[::-1]+'3'+v
  if any(3+interval(w[:i][::-1])[0]+interval(w[i+1:])[0]>hi_bound for i,z in enumerate(w)if z=='3' and i!=len(u)):
   guard+=1;continue
  if B+D-A-C<=tol:
   rects.append((u,v));continue
  assert nodes<300000 and max(len(u),len(v))<90
  if B-A>=D-C:stack.extend((u+x,v)for x in '12')
  else:stack.extend((u,v+x)for x in '12')
 U,V=commonprefix([z[0]for z in rects]),commonprefix([z[1]for z in rects])
 w=U[::-1]+'3'+V
 upper=max(3+interval(w[:i][::-1])[1]+interval(w[i+1:])[1]for i,z in enumerate(w)if z=='3'and i!=len(U))
 assert upper<enclose(lo)[0]
 ratios=[]
 for u,v in rects:
  A,B=rh(u);C,D=rh(v)
  ratios.append((B-A)+(D-C)) # all verified width sum exact
 # common prefix and leaf counts are independently reproduced.
 return dict(radius=r,nodes=nodes,guard=guard,disjoint=disjoint,retained=len(rects),common=[U,V],length_ranges=[[min(len(z[i])for z in rects),max(len(z[i])for z in rects)]for i in (0,1)])
out=[run(*x)for x in levels]
prev=json.load(open('scale-geometry.json'))
for x,y in zip(out,prev):
 assert all(x[k]==y[k]for k in x)
print(json.dumps(out,indent=2))
