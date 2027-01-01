from pressure import *
import heapq, itertools, random
from collections import deque
raw, E=load(Path(sys.argv[1]));B,CE=compress(E);N=len(B);s=F(sys.argv[2]);Q=10**8
p,q=s.numerator,s.denominator
# Additive cost from exact lower derivative per compressed path edge.
rows=[[(j,l,r,math.log(D(l)/576))for j,l,r in row]for row in CE]
rev=[[]for _ in B]
for i,row in enumerate(rows):
 for j,l,r,c in row:rev[j].append((i,c))
# Prefix from the global core root to a chosen return state.
base=json.load(open('multi-tiny.json'));parent={0:None};todo=[0]
for i in todo:
 for j,a in E[i]:
  if j not in parent:parent[j]=(i,a);todo.append(j)
def prefix(j):
 z=[]
 while parent[j] is not None:
  j,a=parent[j];z.append(a)
 z.reverse();return [base['prefix'][0]+''.join(str(a)for a in z if a<=3),base['prefix'][1]+''.join(str(a-3)for a in z if a>=4)]
def distances(root):
 d=[float('inf')]*N;d[root]=0;Qh=[(0,root)]
 while Qh:
  c,i=heapq.heappop(Qh)
  if c>d[i]:continue
  for j,z in rev[i]:
   if c+z<d[j]:d[j]=c+z;heapq.heappush(Qh,(c+z,j))
 return d
def accept(trie,w):
 z=trie
 for a in w:
  if '$'in z:return False
  if a not in z:z[a]={}
  z=z[a]
 if z:return False
 z['$']=True;return True
def extract(root,limit=500000,loops_limit=15000):
 d=distances(root);counter=itertools.count();heap=[]
 for j,l,r,c in rows[root]:heapq.heappush(heap,(c+d[j],next(counter),c,j,l,r))
 trie={};found=[];weights=[];total=0;visited=0;complete=0
 while heap and visited<limit and complete<loops_limit:
  est,_,cost,j,l,r=heapq.heappop(heap);visited+=1
  if j==root:
   complete+=1
   if not(l and r)or not accept(trie,l):continue
   z=weight(D(l),p,q,Q)
   if z==0:continue
   found.append([l,r]);weights.append(z);total+=z
   if total>Q:
    out=dict(t=base['t'],prefix=prefix(B[root]),returns=found,weights=weights,weight_denominator=Q,s=str(s),root=B[root])
    json.dump(out,open('many-returns-'+str(s).replace('/','_')+'.json','w'),indent=2)
    print('SUCCESS root',B[root],'prefix',list(map(len,out['prefix'])),'loops',len(found),'complete',complete,'visited',visited,'weight',total,'length max',max(map(lambda x:len(x[0]),found)),flush=True);return True
   continue
  if len(heap)>1000000:break
  for k,a,b,c in rows[j]:heapq.heappush(heap,(cost+c+d[k],next(counter),cost+c,k,l+a,r+b))
 print('root',B[root],'visited',visited,'complete',complete,'accepted',len(found),'total',total,'remaining',len(heap),flush=True)
 return False
# Favor branching vertices with cheaper shortest return.
rank=[]
for i in range(N):
 d=distances(i);scores=sorted(c+d[j] for j,l,r,c in rows[i]);rank.append((sum(scores[:2]),i))
rank.sort()
for _,i in rank[:15]:
 if extract(i):break
