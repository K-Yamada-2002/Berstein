from audit import *
from q3 import Q3
from bisect import bisect_left,bisect_right
data=json.load(open('exact-roots.json'))
a,b=[Q3(*map(F,data['union_gap'][k]['exact']))for k in ('left','right')]
assert a<b
def value(w,z):
 A,B,C,D=mat(w);x,y=A*z.a+B,A*z.b;u,v=C*z.a+D,C*z.b
 n=u*u-3*v*v
 return Q3((x*u-3*y*v)/n,(y*u-x*v)/n)
lo=Q3(F(-1,2),F(1,2));hi=Q3(F(-1),F(1))
@lru_cache(None)
def rh(w):return tuple(sorted(value(w,z)for z in (lo,hi)))
def enclose(z):return tuple(sorted(z.a+z.b*F(n,Q)for n in (s,s+1)))
al,ah=enclose(a);bl,bh=enclose(b)
t1,t3=bounds();assert t1[1]<al<ah<bl<bh<t3[0]
assert bh-al<F(6165,10**30)
def check_union():
 results=[]
 for record in data['roots']:
  l,r=[Q3(*map(F,record[k]['exact']))for k in ('left','right')]
  assert l<=a<b<=r
  pending=[tuple(record['root'])];count=done=0
  while pending:
   u,v=pending.pop();count+=1
   p,q=rh(u);x,y=rh(v)
   if Q3(F(3))+q+y<=l or Q3(F(3))+p+x>=r:done+=1;continue
   assert count<100000 and max(len(u),len(v))<120
   if len(u)-len(record['root'][0])<=len(v)-len(record['root'][1]):pending.extend((u+c,v)for c in '12')
   else:pending.extend((u,v+c)for c in '12')
  for side,target in [('left',l),('right',r)]:
   u,v=record[side]['outward'];pu,pv=record[side]['periods']
   assert value(u,lo if pu=='21'else hi)+value(v,lo if pv=='21'else hi)+Q3(F(3))==target
   assert u.startswith(record['root'][0])and v.startswith(record['root'][1])
  results.append(dict(visited=count,leaves=done))
 return results
def check_model():
 words=[''.join(w)for w in product('123',repeat=6)]
 # Start with every pair of length-six ternary prefixes. Matrix hulls
 # are strictly ordered and separated, so bisection enumerates all
 # retained rectangles, with immediately preceding/succeeding checks.
 cols=sorted((interval(w)[0],interval(w)[1],w)for w in words)
 assert all(cols[i][1]<cols[i+1][0]for i in range(len(cols)-1))
 lows=[z[0]for z in cols];highs=[z[1]for z in cols]
 stack=[]
 for u in words:
  x,y=interval(u)
  loidx=bisect_left(highs,al-3-y);hiidx=bisect_right(lows,bh-3-x)
  assert loidx==0 or highs[loidx-1]<al-3-y
  assert hiidx==len(cols) or lows[hiidx]>bh-3-x
  for i in range(loidx,hiidx):
   v=cols[i][2];stack.append((u,v))
 roots=len(stack);count=guard=disjoint=0;maxd=0
 while stack:
  u,v=stack.pop();count+=1;maxd=max(maxd,len(u),len(v))
  p,q=rh(u);x,y=rh(v)
  if Q3(F(3))+q+y<=a or Q3(F(3))+p+x>=b:disjoint+=1;continue
  w=u[::-1]+'3'+v
  if any(3+interval(w[:i][::-1])[0]+interval(w[i+1:])[0]>bh for i,z in enumerate(w)if z=='3'and i!=len(u)):
   guard+=1;continue
  assert count<50000 and maxd<110
  if len(u)<=len(v):stack.extend((u+c,v)for c in '12')
  else:stack.extend((u,v+c)for c in '12')
 for side,target in [('left',a),('right',b)]:
  u,v=data['union_gap'][side]['outward'];pu,pv=data['union_gap'][side]['periods']
  assert all(z in '12'for z in u[6:]+v[6:])
  assert value(u,lo if pu=='21'else hi)+value(v,lo if pv=='21'else hi)+Q3(F(3))==target
  U=u+pu*25;V=v+pv*25;w=U[::-1]+'3'+V
  for i,d in enumerate(w):
   if d=='3'and i!=len(U):assert 3+interval(w[:i][::-1],J)[1]+interval(w[i+1:],J)[1]<al
 return dict(initial_pairs=len(words)**2,initial_retained=roots,visited=count,guard=guard,disjoint=disjoint,max_prefix=maxd)
def witness():
 row=json.loads(open('escape.jsonl').read().splitlines()[-1]);u,v=row['left'],row['right']
 a1,b1=interval(u,TW);c,d=interval(v,TW)
 assert ah<3+a1+c<3+b1+d<bl
 w=u[::-1]+'3'+v
 radius=max([0]+[i+1 for arm in (u,v)for i,z in enumerate(arm)if z=='3'])
 assert radius==7
 other=[3+interval(w[:i][::-1],TW)[1]+interval(w[i+1:],TW)[1]for i,z in enumerate(w)if z=='3'and i!=len(u)]
 assert max(other)<3+a1+c
 assert all(z not in w for z in ('3132','2313'))
 f,g=evaluate(u);p,q=evaluate(v)
 return dict(radius=radius,left=u,right=v,exact=[str(3+f+p),str(g+q)],central=[text(3+a1+c),text(3+b1+d)],other_upper=[text(x)for x in other])
if __name__=='__main__':
 print(json.dumps(dict(root_audits=check_union(),full_radius6=check_model(),witness=witness()),indent=2))
