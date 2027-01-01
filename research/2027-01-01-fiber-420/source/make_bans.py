from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json,sys
T=F(21,5);cap=F('4.199999');J=(F(5,19),F(19,24));R=int(sys.argv[1])if len(sys.argv)>1 else 7
# Independent exact CF recurrences.
def hull(w):
 a,b=J
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
def bounds(x,y):
 a,b=hull(x);c,d=hull(y);return 3+a+c,3+b+d
def gen(t,inner):
 bad={};stack=[('','')];stats=[0,0,0,0];max_hi=F(0)
 while stack:
  x,y=stack.pop();w=x[::-1]+'3'+y;stats[0]+=1;lo,hi=bounds(x,y)
  if hi<t:stats[1]+=1;max_hi=max(max_hi,hi);continue
  if lo>t or (inner and len(x)+len(y)==2*R):
   stats[2]+=1;bad[w]=(len(x),lo,hi);continue
  if len(x)+len(y)==2*R:stats[3]+=1;continue
  if len(x)<len(y):stack += [(x+d,y)for d in '123']
  else:stack += [(x,y+d)for d in '123']
 for w,(i,lo,hi)in list(bad.items()):bad[w[::-1]]=(len(w)-1-i,lo,hi)
 # Remove any word containing a shorter forbidden factor (same shift language).
 B=set(bad);keep=[]
 for w in sorted(B,key=lambda x:(len(x),x)):
  if not any(u in w for u in keep):keep.append(w)
 B=set(keep);assert B=={w[::-1]for w in B}
 return B,bad,stats,max_hi
for name,threshold,inner in [('necessary',T,False),('inner',cap,True)]:
 B,bad,stats,max_hi=gen(threshold,inner);p=Path(f'{name}-{R}.bans');p.write_text('\n'.join(sorted(B))+'\n');Path(f'{name}-{R}.json').write_text(json.dumps({'t':str(threshold),'radius':R,'bans':[[w,bad[w][0],str(bad[w][1]),str(bad[w][2])]for w in sorted(B)],'nodes':stats,'max_safe_upper':str(max_hi)},indent=2)+'\n');print(name,R,len(B),stats,'max accepted',float(max_hi))
