from chain_escape import *
from os.path import commonprefix
from decimal import Decimal,localcontext
from collections import Counter
def rat3(x):
 a,b=map(F,x);Q1=1<<160;s1=isqrt(3*Q1*Q1)
 return sorted(a+b*F(n,Q1)for n in (s1,s1+1))
def enclose(record):return rat3(record['left']['exact'])[0],rat3(record['right']['exact'])[1]
def text(x,n=30):
 with localcontext()as c:
  c.prec=n
  return str(Decimal(x.numerator)/Decimal(x.denominator))
D=json.load(open('exact-roots.json'));D4=json.load(open('maximal4.json'))
levels=[(5,('22132','12213'),enclose(D4)),(6,('221133','122211'),enclose(D['roots'][0])),(7,('2212132','1221233'),enclose(D['roots'][1]))]
def run(r,root,span):
 al,ah=directed(span[0]-3);bl,bh=directed(span[1]-3);tol=bh-al
 stack=[root];nodes=guard=disjoint=0;rects=[]
 while stack:
  u,v=stack.pop();nodes+=1;A,B=mix(u,r);C,D=mix(v,r)
  if B+D<al or A+C>bh:disjoint+=1;continue
  w=u[::-1]+'3'+v
  if any(apply(w[:i][::-1],BL,BH)[0]+apply(w[i+1:],BL,BH)[0]>bh for i,z in enumerate(w)if z=='3' and i!=len(u)):
   guard+=1;continue
  if B+D-A-C<=tol:
   rects.append((u,v,B-A,D-C));continue
  assert nodes<300000 and max(len(u),len(v))<90
  if B-A>=D-C:stack.extend((u+x,v)for x in '12')
  else:stack.extend((u,v+x)for x in '12')
 assert rects
 U,V=commonprefix([z[0]for z in rects]),commonprefix([z[1]for z in rects])
 assert len(U)>=r and len(V)>=r
 w=U[::-1]+'3'+V
 upper=max(3*Q+apply(w[:i][::-1],BL,BH)[1]+apply(w[i+1:],BL,BH)[1]for i,z in enumerate(w)if z=='3'and i!=len(U))
 return dict(radius=r,root=list(root),nodes=nodes,guard=guard,disjoint=disjoint,retained=len(rects),common=[U,V],
             length_ranges=[[min(len(z[i])for z in rects),max(len(z[i])for z in rects)]for i in (0,1)],
             ratio_range=[text(min(F(x,y)for u,v,x,y in rects)),text(max(F(x,y)for u,v,x,y in rects))],
             all_binary_tails_noncentral_upper=text(F(upper,Q)),target_width=text(F(tol,Q)))
print(json.dumps([run(*x)for x in levels],indent=2))
