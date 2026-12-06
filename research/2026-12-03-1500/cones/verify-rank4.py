"""Independent pure replay of a finite exact W13 cone pilot."""
from cone import *
import json,sys,copy
D=json.load(open(sys.argv[1]if len(sys.argv)>1 else 'rank4-certificate.json'))
Z=(F(1,4),F(4,5))
norm=lambda v:tuple(y/max(map(abs,v)) for y in v)
def valid(v,l,r):
 W=(Z[len(l)%2],Z[len(r)%2]);X=(Z[1-len(l)%2],Z[1-len(r)%2])
 return signs(v,W,X)
def check(a,v,l,r,budget):
 assert valid(v,l,r)
 nondegenerate(v)
 assert in_cone(v[-1],v)
 for s in [l,r]:assert not any(x in s for x in D['forbidden'])
 if a.get('leaf'):
  assert not budget
  return (1,0,0)
 if 'move'in a:
  x,y=a['move'];assert budget>0 and x and y
  p,q,k=check(a['child'],[norm(follow(w,x,y)) for w in v],l+x,r+y,budget-1)
  return (p,q,k+1)
 i,j=a['split'];assert 0<=i<j<len(v)
 b=list(v);c=list(v);b[i]=norm(mid(v[i],v[j]));c[j]=b[i]
 p,q,k=check(a['left'],b,l,r,budget)
 x,y,z=check(a['right'],c,l,r,budget)
 return (p+x,q+y+1,k+z)
R=[tuple(map(F,u))for u in D['rays']]
l,r=D['root']
for z in map(F,D['target_line']):
 assert in_cone(follow((F(0),F(1),F(1),3-z),l,r),R)
a=D['certificate'];n,b,m=check(a,R,l,r,D['depth'])
mut=copy.deepcopy(a);bad=mut
while 'split'in bad:bad=bad['left']
bad['move'][0]='2121311131212'
try:check(mut,R,l,r,D['depth'])
except AssertionError:pass
else:raise AssertionError('forbidden extension not rejected')
print(json.dumps({'full_rank':4,'finite_complete_depth':D['depth'],'leaves':n,
                  'bisections':b,'legal_word_moves':m,'mutation_rejected':True,'recursive_closure':False}))
