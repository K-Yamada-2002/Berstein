"""Closed exact certificate for the elementary one-point height 4."""
from cone import *
from itertools import product
# t=4, left root empty, right root 2. Both residual tails will be
# [0;overline{1}]. The left arm can start with 1 because there are
# no restrictions here other than using {1,2} off the central mark.
v=follow((0,1,1,-1),'','2')
x=follow(v,'1','')
w=follow(x,'','1')
y=follow(w,'1','')
assert follow(y,'','1')==v
states=[[p]for p in [v,x,w,y]]
tests=[{'move':('1','')if i%2==0 else ('','1'),'dest':(i+1)%4}for i in range(4)]
realm=list(product((F(1,4),F(4,5)),repeat=2))
corners=[(min(realm,key=lambda t:value(r[0],*t)),max(realm,key=lambda t:value(r[0],*t)))for r in states]
grammar=lambda i,l,r,j:(l,r,j)==(*tests[i]['move'],tests[i]['dest'])
assert check_closed(states,tests,corners,grammar)==4
assert all(nondegenerate(r)[1]==2 for r in states)
try:nondegenerate([v,tuple(-c for c in v)])
except AssertionError:pass
else:raise AssertionError('singular mixed cone accepted')
try:check_closed(states,tests[:3]+[{'move':('','1'),'dest':1}],corners,lambda *args:True)
except AssertionError:pass
else:raise AssertionError('wrong destination accepted')
print('four closed one-sided leaves; singular-cone and wrong-destination mutations rejected')
