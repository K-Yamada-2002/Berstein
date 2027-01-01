"""Find actual paired exceptional histories inside audited residual
leaves after exact old-preimage clipping. Positive result includes
actual receiver bin and inward old-hand atom; negative bounded searches
are not impossibility statements."""
from pathlib import Path
import json,sys,time
src=Path('evening/unpack/diagnostic/physical-threat-witnesses.py').read_text()
exec(src[:src.index('source=Path(sys.argv')])
A=json.load(open('exceptional-adaptive-preimage8-safe.json'));R=json.load(open('../obstruction-main/witness.json'))
target=next(v for v,g in enumerate(G)if g==(26,('2',)));end=nxt[target,3]
def right_histories(r,K,N):
 low,high=r;l,h=max(F(0),1/high-3),min(F(1),1/low-3)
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
count=int(sys.argv[3])if len(sys.argv)>3 else 8
leaves=[r for r in A['records']if r['index']in A['unresolved']]
leaves.sort(key=lambda a:sum(F(h)-F(l)for l,h in a['remaining']),reverse=True)
out=[]
for rec in leaves[:count]:
 start=time.monotonic();x,y,rr=[tuple(map(F,v))for v in rec['box']];need=[tuple(map(F,v))for v in rec['remaining']]
 X,nx,bx=histories(20,x[0]*Q,x[1]*Q,K,N);Y,ny,by=right_histories(y,K,N)
 X=augment(X,27,'1213',True,3,1);Y=augment(Y,6,'312',False,3,1)
 hit,tests=target_pair(X,Y,1,rr[0]*Q,rr[1]*Q,1,R['receiver_bin'],1^((4+3)%2),R['reflected_atom'],
    [(l*D*Q,h*D*Q)for l,h in need],20,22)
 obj=dict(leaf=rec['index'],depth=K,limit=N,left_histories=len(X),right_histories=len(Y),left_nodes=nx,right_nodes=ny,
          bounded=[bx,by],pair_tests=tests,elapsed=time.monotonic()-start,witness=None)
 if hit:
  x,y,r,c,common,overlap,t=hit
  obj['witness']=dict(left=serial(x),right=serial(y),source_ratio=[str(z)for z in r],receiver_ratio=[str(z)for z in c],
    inward_old_atom=[str(z)for z in common],overlap=[str(z)for z in overlap],normalized_height=str(t),parent_cell=int(t*D))
  assert obj['witness']['parent_cell']==194
 out.append(obj);print(rec['index'],bool(hit),len(X),len(Y),tests,obj['elapsed'],file=sys.stderr,flush=True)
 if hit:break
print(json.dumps(dict(results=out,scope='bounded search; positive witness has exact incoming threatened geometry and residual point'),indent=2))
