from pathlib import Path
from fractions import Fraction as F
import sys,json
p=(Path(__file__).resolve().parents[1]/'repo/research/2026-12-20-width');sys.path.insert(0,str(p))
from chart import Chart,digits
name,rootnum,S,K=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
d=Path(name);lines=(d/'chart').read_text().splitlines();N,W,D,T,Q=map(int,lines[0].split())
st=[list(map(int,l.split()))for l in lines[1:N+1]]
exts=[list(map(int,l.split()))for l in lines[N+2:]];assert len(exts)==2 and all(len(row)==N for row in exts)
boxes=[(F(s[3],Q),F(s[4],Q))for s in st]
# Shape supports are always outer; exact rational endpoints during traversal.
bins=[[(F(s[3]+(s[4]-s[3])*j//S,Q),F(s[3]+(s[4]-s[3])*(j+1)//S,Q))for j in range(S)] for s in st]
mark=[[False]*S for _ in st]
def step(r,a):l,h=r;return 1/(a+h),1/(a+l)
def add(i,r):
 l,h=r;assert boxes[i][0]<=l<=h<=boxes[i][1]
 for j,(x,y) in enumerate(bins[i]):
  if max(x,l)<=min(y,h):mark[i][j]=True
 for e in exts:
  if e[i]>=0:add(e[i],r)
def visit(i,r,k):
 if not k:add(i,r);return 1
 return sum(visit(j,step(r,a),k-1)for a,j in enumerate(st[i][:3],1)if j>=0)
count=sum(visit(i,boxes[i],K)for i in range(N))
j=json.load(open(d/'roots.json'));B=json.load(open(j['source']))['bans'];c=Chart(tuple(B),W,D,'2.42',memory=j['memory'],group=j['group'])
root=j['roots'][rootnum];early=0
for w in root['pair']:
 i=c.index[c.key(digits(w))];r=F(0)
 for a in map(int,w):r=1/(a+r)
 for k in range(K):early+=visit(i,(r,r),k)
assert all(any(x)for x in mark)
(d/f'shape-{rootnum}-S{S}.mask').write_text(f'{N} {S}\n'+''.join(''.join('1' if x else '0'for x in row)+'\n'for row in mark))
r={'root':root,'all_paths':count,'early_paths':early,'marked':sum(map(sum,mark)),'total':N*S,'S':S,'K':K}
(d/f'shape-{rootnum}-S{S}.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r))
