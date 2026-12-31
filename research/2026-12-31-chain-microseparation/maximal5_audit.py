"""Independent matrix/rationalized radical check of maximal radius-five model gap."""
from audit import *
from q3 import Q3
data=json.load(open('maximal5.json'))
left,right=(Q3(*map(F,data[name]['exact'])) for name in ('left','right'))
assert left<right
# Matrix substitution into the two binary extrema, no iterative radical recurrence.
def matrix_value(w,z):
 a,b,c,d=mat(w)
 ex=a*z.a+b;ey=a*z.b;fx=c*z.a+d;fy=c*z.b
 norm=fx*fx-3*fy*fy
 return Q3((ex*fx-3*ey*fy)/norm,(ey*fx-ex*fy)/norm)
lo=Q3(F(-1,2),F(1,2));hi=Q3(F(-1),F(1))
@lru_cache(None)
def radical_hull(w):return tuple(sorted(matrix_value(w,z)for z in (lo,hi)))
def rational_enclosure(z):
 return tuple(sorted(z.a+z.b*F(k,Q)for k in (s,s+1)))
ar,br=rational_enclosure(left)[0],rational_enclosure(right)[1]
words=[''.join(w)for w in product('123',repeat=5)]
stack=[]
for u,v in product(words,repeat=2):
 a,b=interval(u);c,d=interval(v)
 if 3+a+c<=br and 3+b+d>=ar:stack.append((u,v))
roots=len(stack);count=guard=disjoint=0
while stack:
 u,v=stack.pop();count+=1
 a,b=radical_hull(u);c,d=radical_hull(v)
 if Q3(F(3))+b+d<=left or Q3(F(3))+a+c>=right:disjoint+=1;continue
 w=u[::-1]+'3'+v
 if any(3+interval(w[:i][::-1])[0]+interval(w[i+1:])[0]>br for i,z in enumerate(w)if z=='3'and i!=len(u)):
  guard+=1;continue
 assert count<50000 and max(len(u),len(v))<90
 if len(u)<=len(v):stack.extend((u+z,v)for z in '12')
 else:stack.extend((u,v+z)for z in '12')
# Check both endpoints from independently evaluated matrix values and direct periodic tails.
for name,target in [('left',left),('right',right)]:
 u,v=data[name]['outward'];pu,pv=data[name]['binary_periods']
 vals=[]
 for w,z in [(u,pu),(v,pv)]:
  vals.append(matrix_value(w,lo if z=='21'else hi))
 assert Q3(F(3))+vals[0]+vals[1]==target
 U=u+pu*20;V=v+pv*20;w=U[::-1]+'3'+V
 assert all(z in '12'for z in u[5:]+v[5:])
 for i,z in enumerate(w):
  if z=='3'and i!=len(U):assert 3+interval(w[:i][::-1],J)[1]+interval(w[i+1:],J)[1]<ar
# Some already certified radius6 witnesses are strictly in this exact model gap.
from decimal import Decimal
mid=F(data['probe']);assert left<Q3(mid)<right
inside=0
for row in map(json.loads,open('witnesses1024.jsonl')):
 u,v=row['left'],row['right'];a,b=interval(u,TW);c,d=interval(v,TW)
 if 3+a+c>rational_enclosure(left)[1] and 3+b+d<rational_enclosure(right)[0]:
  assert row['r']==6;inside+=1
assert inside>=60
print(json.dumps(dict(roots=roots,visited=count,guard=guard,disjoint=disjoint,inside_radius6_witnesses=inside),indent=2))
