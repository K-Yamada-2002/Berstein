from independent import *
from collections import Counter
words=[''.join(w)for w in product('123',repeat=7)]
cols=sorted((interval(w)[0],interval(w)[1],w)for w in words)
assert all(cols[i][1]<cols[i+1][0]for i in range(len(cols)-1))
lows=[z[0]for z in cols];highs=[z[1]for z in cols]
stack=[]
for u in words:
 x,y=interval(u)
 i=bisect_left(highs,al-3-y);j=bisect_right(lows,bh-3-x)
 assert i==0 or highs[i-1]<al-3-y
 assert j==len(cols) or lows[j]>bh-3-x
 stack.extend((u,cols[k][2])for k in range(i,j))
roots=len(stack);count=guard=disjoint=0;forced=Counter();maxd=0
C=('2212132','1221233')
while stack:
 u,v=stack.pop();count+=1;maxd=max(maxd,len(u),len(v))
 p,q=rh(u);x,y=rh(v)
 if Q3(F(3))+q+y<=a or Q3(F(3))+p+x>=b:disjoint+=1;continue
 w=u[::-1]+'3'+v
 if any(3+interval(w[:i][::-1])[0]+interval(w[i+1:])[0]>bh for i,z in enumerate(w)if z=='3'and i!=len(u)):
  guard+=1;continue
 if (u[:7],v[:7]) in (C,C[::-1]):
  forced[(u[:7],v[:7])]+=1;continue
 assert count<50000 and maxd<100
 if len(u)<=len(v):stack.extend((u+c,v)for c in '12')
 else:stack.extend((u,v+c)for c in '12')
assert len(forced)==2
print(json.dumps(dict(total_initial_pairs=len(words)**2,initial_retained=roots,visited=count,guard=guard,disjoint=disjoint,forced=[[u,v,n]for (u,v),n in forced.items()],max_prefix=maxd),indent=2))
