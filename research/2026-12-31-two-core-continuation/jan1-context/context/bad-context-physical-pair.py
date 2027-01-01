"""Search actual paired finite source histories for exceptional predecessor
26 with live suffix 2. A positive pair shows that conditional one-digit
repair is not automatically an all-history proof. Negative bounded result
is not an impossibility statement."""
from pathlib import Path
import json
src=Path('evening/unpack/diagnostic/physical-threat-witnesses.py').read_text()
exec(src[:src.index('source=Path(sys.argv')])
R=json.load(open('../obstruction-main/witness.json'));i,j,sign,ra,rb,xa,xb,ya,yb=R['box']
target=next(v for v,g in enumerate(G)if g==(26,('2',)))
end=nxt[target,3];assert G[end]==(22,())
# Enumerate ONLY inverse histories for right whose last monitor edge is
# that exceptional state26 --3--> state22.
def right_histories(K,N):
 low,high=F(ya,Q),F(yb,Q)
 l,h=max(F(0),1/high-3),min(F(1),1/low-3)
 stack=[(target,l,h,(3,))];out=[];nodes=0;bounded=False
 while stack:
  v,l,h,w=stack.pop();nodes+=1
  if nodes>N:bounded=True;break
  if v<2 and l<=seeds[v]<=h:
   W=w[::-1];start=v;p,q=(8,13)if v==0 else(10,13)
   for d in W:start=nxt[start,d];p,q=q,d*q+p
   assert start==end and low<=F(p,q)<=high
   out.append(dict(root=v,vertex=end,word=''.join(map(str,W)),state=22,live=G[end][1],p=p,q=q,width=width(22,p,q)))
  if len(w)>=K:continue
  for a,d in prev[v]:
   if h<=0:continue
   A=max(F(0),1/h-d);B=min(F(1),1/l-d)if l>0 else F(1)
   if A<=B:stack.append((a,A,B,w+(d,)))
 return out,nodes,bounded
K=int(sys.argv[1])if len(sys.argv)>1 else 26;N=int(sys.argv[2])if len(sys.argv)>2 else 100000
X,nx,bx=histories(20,xa,xb,K,N);Y,ny,by=right_histories(K,N)
hit=find_pair(X,Y,sign,ra,rb)
R=dict(depth=K,limit=N,left_histories=len(X),right_histories=len(Y),left_nodes=nx,right_nodes=ny,bounded=[bx,by],pair=None)
if hit:
 x,y,r=hit;R['pair']=dict(left=serial(x),right=serial(y),ratio=list(map(str,r)))
print(json.dumps(R,indent=2))
