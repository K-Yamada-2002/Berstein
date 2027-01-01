from pathlib import Path
import sys,json,math
from fractions import Fraction as F

def load(p):
 rows=[list(map(int,l.split()))for l in Path(p).read_text().splitlines()];N=rows[0][0];assert len(rows)==N+1
 st=[x[:6]for x in rows[1:]];E=[[(x[j],x[j+1])for j in (6,8,10)if x[j]>=0]for x in rows[1:]];return st,E
def compress(E):
 B=[i for i,e in enumerate(E)if len(e)>1 or i==0];ids={x:i for i,x in enumerate(B)};edges=[]
 for i in B:
  row=[]
  for j,a in E[i]:
   seq=[a];guard=set()
   while j not in ids:
    assert len(E[j])==1 and j not in guard;guard.add(j);j,a=E[j][0];seq.append(a)
   l=''.join(str(x)for x in seq if x<=3);r=''.join(str(x-3)for x in seq if x>=4)
   row.append((ids[j],l,r))
  edges.append(row)
 return B,edges
def D(w):
 c,d=0,1
 for k in w:c,d=d,c+int(k)*d
 return (19*c+24*d)**2
def weight(d,p,q,Q):
 lo,hi=0,Q+1
 while lo+1<hi:
  m=(lo+hi)//2
  if m**q*d**p<=Q**q*576**p:lo=m
  else:hi=m
 return lo
def cert(path,s,write=False):
 st,E=load(path);B,edges=compress(E);p,q=s.numerator,s.denominator;Q=10**10
 weighted=[[(j,l,r,weight(D(l),p,q,Q))for j,l,r in e]for e in edges]
 N=len(B);rows=[[(j,z/Q)for j,l,r,z in row]for row in weighted];v=[1.0]*N
 for k in range(2000):
  y=[v[i]+sum(z*v[j]for j,z in row)for i,row in enumerate(rows)];mx=max(y);y=[x/mx for x in y]
  if max(abs(x-y0)for x,y0 in zip(y,v))<1e-13:v=y;break
  v=y
 ratios=[sum(z*v[j]for j,z in row)/v[i]for i,row in enumerate(rows)]
 vint=[max(1,int(round(x*1e12)))for x in v]
 good=all(sum(z*vint[j]for j,l,r,z in row)>Q*vint[i]for i,row in enumerate(weighted))
 print(path,'states',len(E),'compressed',N,'edges',sum(map(len,edges)),'s',str(s),'rho range',min(ratios),max(ratios),'exact cert',good,flush=True)
 if good and write:
  out=dict(core=path.name,s=str(s),Q=Q,nodes=B,vector=vint,edges=weighted)
  Path(path.stem+'-pressure-'+str(s).replace('/','_')+'.json').write_text(json.dumps(out,indent=2)+'\n')
 return good
if __name__=='__main__':
 for p in sys.argv[1:]:
  for s in ('1/34','1/25','1/20','3/50','1/16'):
   cert(Path(p),F(s),True)
