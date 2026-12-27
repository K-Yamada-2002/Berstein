from fractions import Fraction as Q
from itertools import pairwise
import json
# Both old and new point lists cover up to the known included interval from B;
# 4.312 is above B and no gap lies above B. The last partial gap only decreases.
def calc(N):
 vals=sorted({Q(p,n) for n in range(1,N+1) for p in range((41*n+9)//10,4312*n//1000+1)})
 assert vals[0]==Q(41,10) and vals[-1]>Q('4.311801590503168319')
 g,a,b=max((b-a,a,b) for a,b in pairwise(vals))
 return dict(count=len(vals),max_adjacent=str(g),left=str(a),right=str(b))
old,new=calc(220),calc(300)
assert old['max_adjacent']=='1/868' and new['max_adjacent']=='1/1188'
print(json.dumps(dict(old=old,new=new,ratio=str(Q(new['max_adjacent'])/Q(old['max_adjacent']))),indent=2))
