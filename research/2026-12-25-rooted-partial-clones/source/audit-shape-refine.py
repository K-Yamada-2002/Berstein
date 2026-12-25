"""Independent integer-continuant audit of exact reachable shape support.
No Fraction recursion, no calls to the discovery generator."""
import sys,json
from pathlib import Path
from bisect import bisect_left,bisect_right
S,K=map(int,sys.argv[1:])
p=Path('.')
v=list(map(int,(p/'chart').read_text().split()));N,W,D,T,Q=v[:5]
assert Q==2**40
st=[v[5+9*i:5+9*(i+1)] for i in range(N)]
part=v[5+9*N+W*T+1:];assert len(part)==N
old=(p/'shape.mask').read_text().split()
assert list(map(int,old[:2]))==[N,16] and len(old[2:])==N
out=(p/f'shape-{S}-{K}.mask').read_text().split()
assert list(map(int,out[:2]))==[N,S] and len(out[2:])==N
assert S%16==0
knots=[[r[3]+(r[4]-r[3])*k//S for k in range(S+1)]for r in st]
for i,q in enumerate(knots):
 assert all(x<y for x,y in zip(q,q[1:]))
 assert all(q[k*S//16]==st[i][3]+(st[i][4]-st[i][3])*k//16 for k in range(17))
 assert all(b=='0' or old[2+i][k//(S//16)]=='1' for k,b in enumerate(out[2+i]))
found=[set()for _ in st]
def record(i,a,b,c,d):
 # a/b <= c/d, both in exact dyadic state range
 assert a*d<=c*b
 lo,hi=st[i][3:5]
 assert lo*b<=Q*a and Q*c<=hi*d
 start=max(0,bisect_left(knots[i],(Q*a+b-1)//b)-1)
 stop=min(S,bisect_right(knots[i],Q*c//d))
 assert start<stop
 found[i].update(range(start,stop))
 if part[i]>=0:
  j=part[i];assert part[j]<0
  record(j,a,b,c,d)
def path(i,a,b,c,d,k):
 if not k:record(i,a,b,c,d);return 1
 res=0
 for z,j in enumerate(st[i][:3],1):
  if j>=0:res+=path(j,d,z*d+c,b,z*b+a,k-1)
 return res
# One-digit invariance of envelope and zero-digit restrictions independently.
for i,r in enumerate(st):
 a,c=r[3:5]
 for z,j in enumerate(r[:3],1):
  if j>=0:
   lo,hi=st[j][3:5]
   assert lo*(z*Q+c)<=Q*Q and Q*Q<=hi*(z*Q+a)
 if part[i]>=0:
  lo,hi=st[part[i]][3:5]
  assert lo<=a<=c<=hi
long=sum(path(i,r[3],Q,r[4],Q,K)for i,r in enumerate(st))
short=0
for entry in json.loads((p/'root-bindings.json').read_text()):
 i,j=divmod(entry['row']//W//2,N)
 for state,w in zip((i,j),entry['pair']):
  a,b=0,1
  for z in map(int,w):a,b=b,z*b+a
  short+=sum(path(state,a,b,a,b,k)for k in range(K))
assert all(''.join('1'if k in A else '0'for k in range(S))==out[i+2] for i,A in enumerate(found))
print(json.dumps(dict(S=S,K=K,long_paths=long,short_paths=short,marked=sum(map(len,found)),old_support=sum(x.count('1')for x in old[2:]),subset_of_old=True,exact_mask_equality=True,all_edges_invariant=True)))
