from fractions import Fraction as F
import json,sys
a,b=map(F,open(sys.argv[1]).read().split());width=b-a
ss=[]
for l in open(sys.argv[2]):
 if len(l.split())!=11:continue
 s,d,w,v,u,t,row,lo,hi,L,H=l.split();d=int(d);L,H=F(L),F(H)
 if not 0<=L<=H<=1:continue
 ss.append((L,H,d,w,v,int(u),int(t),int(row),int(lo),int(hi)))
out={}
for d in range((int(sys.argv[3]) if len(sys.argv)>3 else 11)+1):
 intervals=sorted(s for s in ss if s[2]<=d);union=[]
 for s in intervals:
  L,H=s[:2]
  if union and L<=union[-1][1]:union[-1]=(union[-1][0],max(H,union[-1][1]))
  else:union.append((L,H))
 if not union:continue
 best=[];i=0
 for L,H in union:
  x=L
  while x<H:
   choice=max((s for s in intervals if s[0]<=x<s[1]),key=lambda s:s[1]);best.append(choice);x=choice[1]
 out[d]=dict(n_spans=len(intervals),components=[[str(a+width*L),str(a+width*H)] for L,H in union],fractions=[[str(L),str(H)] for L,H in union],cover_fraction=str(sum(H-L for L,H in union)),certificate=[[str(L),str(H),d,w,v,u,t,i,j,k] for L,H,d,w,v,u,t,i,j,k in best])
 print(d,len(intervals),len(union),float(sum(H-L for L,H in union)),len(best),file=sys.stderr)
print(json.dumps(out,indent=2))
