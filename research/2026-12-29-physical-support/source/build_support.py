from fractions import Fraction as F
import json,sys
def merge(intervals):
 out=[]
 for a,b in sorted(set(intervals)):
  if out and a<=out[-1][1]:out[-1]=(out[-1][0],max(b,out[-1][1]))
  else:out.append((a,b))
 return out
q=json.load(open(sys.argv[1]));depth=int(sys.argv[2]);N=len(q['charts']);O=q['labels'].index('*')
val=[[(F(0),F(1))] for i in range(O)]
for _ in range(depth):
 nxt=[[] for _ in range(O)]
 for i,r in enumerate(q['edges'][:O]):
  for d,j in enumerate(r,1):
   if j>=0:nxt[j].extend((1/(F(d)+b),1/(F(d)+a)) for a,b in val[i])
 val=[merge(v) for v in nxt]
val += [merge([v for i in range(O) if j in (q['partial'][i],q['second'][i]) for v in val[i]]) for j in range(O,N)]
T=1<<48;pad=F(1,10**6)
print(N,T)
for i,rr in enumerate(val):
 a,b,c,d=q['charts'][i];x,y=[F(v,2**40) for v in q['shapes'][i]]
 rr=[(max(x,u),min(y,v)) for u,v in rr if max(x,u)<=min(y,v)]
 def mp(x):return (x*d-c)/(a-x*b)
 vv=[(min(mp(x),mp(y)),max(mp(x),mp(y))) for x,y in rr]
 iv=[(int((a-pad)*T//1),-int(-(b+pad)*T//1)) for a,b in vv]
 print(len(iv),*(v for a,b in iv for v in (a,b)))
