"""Exact necessary condition for a robust donor-row return family.
A single actual point with no return into the proposed union rejects that
finite family at the stated move cap; this is not a spectral gap.
"""
from old_multi_lib import *
from collections import Counter
r=json.load(open(sys.argv[6]));p=next(x for x in json.load(open(sys.argv[3])) if x['row']==429 and x['atom']==56)
row=p['row'];w0,v0=p['stem'];i0=row//K//W//2//N;j0=row//K//W//2%N
paths=r[-1]['pieces'];frequent=Counter(m[4] for x in paths for m in x[-1])
pick=[x for x,_ in frequent.most_common(4)]
representatives={}
for a,b,*_,path in paths:
 T=(F(a)+F(b))/2;w,v=w0,v0;i,j=i0,j0
 for l,r,u,t,rid,k,h in path:
  w+=l;v+=r;i,j=u,t
  if rid in pick and rid not in representatives:representatives[rid]=(T,w,v,i,j,k,h)
result=[]
for rid in pick:
 T,w,v,i,j,k,h=representatives[rid];sg=(len(w)+len(v))%2;P,Q,G,Z=hform(w,v,i,j,sg,T)
 # Exact target cell admission of this actual point from an accepted old path.
 hs=[(P,Q,G,Z),(P,Q,G,Z)]
 assert any(r==rid and a==k and b==h for r,a,b,_ in returns(i,j,sg,hs))
 found={};counts=[]
 for d in range(1,int(sys.argv[4])+1):
  cnt=0
  for l in range(d+1):
   for _,_,u,s in branches(i,l)[0]:
    for _,_,v0,t in branches(j,d-l)[0]:
     cnt+=1;f=sg^(d%2)
     a0,a1=[image(i,s,u,x,1) for x in (0,1)];b0,b1=[image(j,t,v0,x,1,(-1)**sg,(-1)**f) for x in (0,1)]
     a,b,c,e=value((P,Q,G,Z),a0,b0,(-1)**l),value((P,Q,G,Z),a1,b0,(-1)**l),value((P,Q,G,Z),a0,b1,(-1)**l),value((P,Q,G,Z),a1,b1,(-1)**l)
     hh=(b-a,c-a,e-b-c+a,-a)
     for dest,a,b,_ in returns(s,t,f,[hh,hh]):
      if dest in pick and dest not in found:found[dest]=[d,u,v0,s,t,a,b]
  counts.append(cnt)
 result.append(dict(row=rid,height=str(T),stems=[w,v],states=[i,j],source_band=[k,h],counts=counts,returns=found))
 print('row',rid,'checked',sum(counts),'target rows',list(found),file=sys.stderr,flush=True)
print(json.dumps(dict(family=pick,rows=result),indent=2))
