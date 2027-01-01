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
pref={int(i):(u,v)for i,u,v in [l.split()for l in open('prefixes.tsv')]}
def prefix(j):return list(pref[j])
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
# Prefer shortest entrance whose complete independent rectangle is guarded.
J=(F(5,19),F(19,24));G=F(139957,34155)
def bounds(w):
 a,b=J
 for k in reversed(w):a,b=1/(int(k)+b),1/(int(k)+a)
 return a,b
rank=[]
for i in range(N):
 u,v=prefix(B[i]);L,R=bounds(u),bounds(v)
 if 3+L[0]+R[0]<=G+F('0.00001') or 3+L[1]+R[1]>=F('4.52173'):continue
 d=distances(i);scores=sorted(c+d[j]for j,l,r,c in rows[i]);rank.append((max(len(u),len(v)),sum(scores[:2]),i,u,v))
rank.sort()
for n,score,i,u,v in rank:
 print("candidate root",B[i],len(u),len(v),"guard margin",float(3+bounds(u)[0]+bounds(v)[0]-G),flush=True)
 if extract(i):break
