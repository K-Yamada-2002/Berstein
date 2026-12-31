from chain_escape import *
from collections import Counter
def outer(ta,tb,r,div,limit):
 al,ah=directed(ta-3);bl,bh=directed(tb-3)
 tol=max(1,(bh-al)//div)
 stack=[('','')];cnt=guard=disjoint=0;pieces=[];depth=0;groups=Counter()
 while stack:
  u,v=stack.pop();cnt+=1
  if cnt>limit:return dict(complete=False,checked=cnt,retained=len(pieces),pending=len(stack))
  A,B=mix(u,r);C,D=mix(v,r)
  if B+D<al or A+C>bh:disjoint+=1;continue
  if len(u)>=r and len(v)>=r:
   w=u[::-1]+'3'+v
   if any(apply(w[:i][::-1],BL,BH)[0]+apply(w[i+1:],BL,BH)[0]>bh for i,z in enumerate(w)if z=='3' and i!=len(u)):
    guard+=1;continue
   if B+D-A-C<=tol:
    pieces.append((max(al,A+C),min(bh,B+D)));groups[(u[:r],v[:r])]+=1;depth=max(depth,len(u),len(v));continue
  if B-A>=D-C:stack.extend((u+x,v)for x in ('123' if len(u)<r else '12'))
  else:stack.extend((u,v+x)for x in ('123' if len(v)<r else '12'))
 intervals=sorted(pieces);cur=al;gaps=[]
 for a,b in intervals:
  if a>cur:gaps.append((cur,a))
  cur=max(cur,b)
 if cur<bh:gaps.append((cur,bh))
 return dict(complete=True,checked=cnt,retained=len(pieces),guard=guard,disjoint=disjoint,depth=depth,groups=[[a,b,n]for (a,b),n in groups.items()],gaps=sorted(gaps,key=lambda x:x[1]-x[0],reverse=True)[:20],gap_count=len(gaps),scale=Q,span=[al,bh])
if __name__=='__main__':
 L=F('4.12604257882887193417594698759');H=F('4.12604257882887193417594699374')
 for div in map(int,sys.argv[1:]):
  t=time.monotonic();z=outer(L,H,7,div,3000000);z.update(div=div,seconds=round(time.monotonic()-t,3));print(json.dumps(z),flush=True)
  if z['complete'] and z['gap_count']>0:break
