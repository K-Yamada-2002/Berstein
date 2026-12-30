from pathlib import Path
from collections import Counter
import json,sys
v=sys.argv[1];rr=list(map(int,sys.argv[2:]));base=Path(f'lower{v}_true')
N,W,*_=map(int,(base/'chart').read_text().splitlines()[0].split())
for n in rr:
 p=base/f'sparse{n}';t=Counter();f=Counter();jt=Counter();jf=Counter()
 for path,c,jc in [(p/'targets',t,jt),(p/'trim.rows',f,jf)]:
  for line in path.open():
   r,m,*_=map(int,line.split());i,j=divmod(r//W//2,N);s=(r//W)%2
   c[(i,j,s)]+=m;jc[j]+=m
 alln=sum(t.values());alld=sum(f.values())
 print(v,n,'total',alld,alln,'rate',alld/alln,'affected pairs',sum(x>0 for x in f.values()))
 for j,k in jf.most_common(5):
  print('right',j,'deleted',k,'targets',jt[j],'rate',k/jt[j],'share',k/alld,'vs',jt[j]/alln)
 for ij,k in f.most_common(4):
  print('pair',ij,k,t[ij],k/t[ij])
