import json,itertools,sys
from collections import deque
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
Q=10**24
DIG='123'
def reduce(bans):
 a=[]
 for w in sorted(set(bans),key=lambda w:(len(w),w)):
  if not any(x in w for x in a):a.append(w)
 return tuple(a)
def build(bans):
 p={''}|{w[:i]for w in bans for i in range(1,len(w))}
 P=sorted(p,key=lambda x:(-len(x),x)); S=['']; idx={'':0}; E=[]
 for w in S:
  row=[]
  for d in DIG:
   t=w+d
   if any(t.endswith(x)for x in bans):row.append(-1);continue
   t=next(x for x in P if t.endswith(x))
   if t not in idx: idx[t]=len(S);S.append(t)
   row.append(idx[t])
  E.append(row)
 live=set(range(len(S)))
 while 1:
  nxt={i for i in live if any(j in live for j in E[i])} & {j for i in live for j in E[i] if j in live}
  if nxt==live:break
  live=nxt
 S1=sorted(live);ix={v:k for k,v in enumerate(S1)}
 R=[[ix.get(j,-1)for j in E[i]]for i in S1]
 G=[[]for _ in S1]
 for i,row in enumerate(R):
  for d,j in enumerate(row,1):
   if j>=0:G[j].append((d,i))
 return [S[i]for i in S1],R,G
def bound(E,G):
 out=[[(d,j)for d,j in enumerate(row,1)if j>=0]for row in E]
 f=[(Q//4,4*Q//5)]*len(E);p=f.copy()
 def step(a,g):
  return [(min(Q*Q//(d*Q+a[j][1])for d,j in row),max(-(-Q*Q//(d*Q+a[j][0]))for d,j in row))for row in g]
 for _ in range(45): f=step(f,out);p=step(p,G)
 return max([3*Q+p[i][1]+f[row[2]][1]for i,row in enumerate(E)if row[2]>=0]+[36*Q//10])
def length_words(R,n):
 # Count distinct length-n words from every live state with subset determinization.
 @lru_cache(None)
 def rec(st,k):
  if k==0:return 1
  t=0
  for i in range(3):
   d=tuple(sorted({R[s][i]for s in st if R[s][i]>=0}))
   if d:t+=rec(d,k-1)
  return t
 return rec(tuple(range(len(R))),n)
def hub_ok(S,R,G):
 k=0
 for _ in range(max(map(len,S))+2):
  k=R[k][1]
  if k<0:return False
 if R[k][1]!=k:return False
 def reach(adj):
  seen={k};q=[k]
  for i in q:
   for j in adj[i]:
    if j not in seen:seen.add(j);q.append(j)
  return len(q)
 return reach([[j for j in row if j>=0]for row in R])==len(S) and reach([[i for d,i in row]for row in G])==len(S)
@lru_cache(None)
def trial(bans):
 S,R,G=build(bans); b=bound(R,G)
 return b,len(S),length_words(R,10),hub_ok(S,R,G)
def grow(path,cap,maxlen,steps):
 src=tuple(json.load(open(path))['bans']); n=F(cap)
 def good(b):return b* n.denominator < Q*n.numerator
 cur=reduce(src); B,N,C,H=trial(cur);assert good(B) and H
 recs=[]
 for k in range(steps):
  pool=[]
  for w in cur:
   if w>w[::-1]:continue
   z=set(cur)-{w,w[::-1]}
   for t in (w,w[::-1]) if w!=w[::-1] else (w,):
    # no extension plus symmetric subset of extensions. Test 0..2 extensions; 3 is old language.
    for c in range(3 if len(w)<maxlen else 1):
     for ds in itertools.combinations(DIG,c):
      candidate=reduce(z|{t+d for d in ds}|{(t+d)[::-1]for d in ds})
      b,s,m,h=trial(candidate)
      if good(b) and h and (m>C or (m==C and len(candidate)<len(cur))):
       pool.append((m,-s,-len(candidate),-b,candidate,w,t+':'+''.join(ds)))
  if not pool:break
  # Added language measured at length ten; minimize actual states in ties.
  c,s,x,b,cur,w,tag=max(pool)
  B,N,C=-b,-s,c
  recs.append(dict(deleted=w,replacement=tag,states=N,words10=C,upper=str(F(B,Q)),bans=cur))
  print(path,cap,maxlen,k,recs[-1],flush=True)
 out={'source':path,'source_bans':src,'source_trial':trial(reduce(src)),'cap':cap,'maxlen':maxlen,'bans':cur,'upper':str(F(B,Q)),'states':N,'words10':C,'steps':recs}
 Path(f'grown-{Path(path).stem}-{cap}-m{maxlen}.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':
 grow(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))
