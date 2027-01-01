"""Bounded exact-word search: diagnostic, not global reachability."""
from fractions import Fraction as F
from pathlib import Path
import math,bisect,json,sys,time
t=Path('chart52').read_text().split();N,W,D,T,Q=map(int,t[:5])
rows=[list(map(int,t[5+9*i:5+9*(i+1)])) for i in range(N)]
off=5+9*N+W*T+1;partial=list(map(int,t[off:off+N]));cuts=list(map(int,t[5+9*N:off]))
S=2**28;fac=2**20
seeds=[([1]*6,F(8,13)),([1,2,3,1],F(10,13))]
def cut(k):
 j,r=divmod(W*T*fac+k,fac);return F(cuts[j]*(fac-r)+cuts[j+1]*r,Q*fac)
R=(cut(-17045651456),cut(-17045651455))
def walk(st,w):
 for d in w:
  st=rows[st][d-1]
  if st<0:return None
 return st
def width_bounds(i,a,q):
 m0,m1,M0,M1=map(lambda v:F(v,Q),rows[i][5:9])
 def width(m,M):return (M-m)/(q*q*(1+a*m)*(1+a*M))
 return width(m1,M0),width(m0,M1)
def collect(i,aa,bb,limit):
 l,h=rows[i][3:5];lo=F(l*(S-aa)+h*aa,Q*S);hi=F(l*(S-bb)+h*bb,Q*S)
 seen=0;ret=[[],[]];start_time=time.monotonic()
 # Propagate the backwards reachable state set; if empty no extension works.
 prev={d:[sum(1<<j for j in range(N) if rows[j][d-1]==k)for k in range(N)] for d in (1,2,3)}
 rel=sum(1<<j for j in range(N)if j==i or partial[j]==i)
 def rec(p,a,b,c,d,states):
  nonlocal seen
  seen+=1
  if states==0:return
  # compare endpoints exactly without instantiating Fraction at every branch
  x,y=F(b,d),F(a+b,c+d)
  if max(x,y)<lo or hi<min(x,y):return
  for j,(seed,s) in enumerate(seeds):
   if len(seed)+len(p)>limit:continue
   val=(a*s+b)/(c*s+d)
   if lo<=val<=hi:
    w=seed+p[::-1]
    for st in range(N):
     last=walk(st,w)
     if last is not None and (last==i or partial[last]==i):
      q=val.denominator
      u,v=width_bounds(i,val,q)
      ret[j].append((float((u+v)/2),len(w)%2,''.join(map(str,w)),val,u,v));break
  if len(p)+min(len(s[0])for s in seeds)>=limit:return
  for digit in (1,2,3):
   n=states;ps=0
   while n:
    bit=n&-n;k=bit.bit_length()-1;n-=bit;ps|=prev[digit][k]
   if ps:rec(p+[digit],b,a+b*digit,d,c+d*digit,ps)
 rec([],1,0,0,1,rel)
 return ret,seen,round(time.monotonic()-start_time,3)
limit=int(sys.argv[1])if len(sys.argv)>1 else 27
L,lc,lt=collect(31,0,1,limit);B,bc,bt=collect(5,166544425,166544426,limit)
out={'max_word_length':limit,'left_counts':list(map(len,L)),'right_counts':list(map(len,B)),'left_visited':lc,'right_visited':bc,'ratio_box':list(map(str,R)),'enumeration_seconds':[lt,bt],'closest_relative_distance':None,'joint_inside':None}
mid=float(sum(R)/2)
best=1e9
for j in (0,1):
 for parity in (0,1):
  ls=[w for w in L[j]if w[1]==parity];rs=sorted(w for w in B[1-j]if w[1]==parity);xs=[w[0]for w in rs]
  for u in ls:
   want=u[0]*mid;k=bisect.bisect_left(xs,want)
   for v in rs[max(k-2,0):min(k+2,len(rs))]:
    rel=abs(v[0]/u[0]/mid-1)
    if rel<best:
     best=rel;out['closest_relative_distance']=rel;out['best_words']=[u[2],v[2]];out['best_ratio_bounds']=[str(v[4]/u[5]),str(v[5]/u[4])]
    if R[0]<=v[4]/u[5] and v[5]/u[4]<=R[1]:
     out['joint_inside']={'words':[u[2],v[2]],'shapes':[str(u[3]),str(v[3])],'ratio_bounds':[str(v[4]/u[5]),str(v[5]/u[4])]}
print(json.dumps(out,indent=2))
