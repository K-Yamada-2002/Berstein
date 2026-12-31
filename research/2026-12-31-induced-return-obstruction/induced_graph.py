'''One-state induced first-return IFS inside the verified ordinary SFT.
All loop words are legal paths from a deterministic quotient state to itself.
Their past and future hulls are independently iterated, narrower than all paths.
'''
from fractions import Fraction as F
from itertools import product
import sys,json
Q=10**12
f,n,L,mode,out=sys.argv[1:];L=int(L);v=next(x for x in json.load(open(f))if x['mask']==int(n));A=set(v['edges']);K=len(next(iter(A)))-1
S=['2'*K]+sorted({w[:-1]for w in A}-{'2'*K});I={w:i for i,w in enumerate(S)};E=[{d:I[(w+d)[1:]]for d in '123' if w+d in A}for w in S]
P=[0]*len(S)
while True:
 sig=[tuple(P[e[d]]if d in e else -1 for d in '123')for e in E];H={};P2=[H.setdefault(x,len(H))for x in sig]
 if P2==P:break
 P=P2
D=[None]*len(H)
for i,e in enumerate(E):
 x={d:P[j]for d,j in e.items()};assert D[P[i]] is None or D[P[i]]==x;D[P[i]]=x
E=D
def M(w):
 a,b,c,d=1,0,0,1
 for k in map(int,w):a,b,c,d=b,a+k*b,d,c+k*d
 return a,b,c,d
def tr(m):a,b,c,d=m;return a,c,b,d
def val(m,x):a,b,c,d=m;return (a*x+b)/(c*x+d)
def hull(m,lo,hi):return sorted((val(m,lo),val(m,hi)))
def outer(a,b):return F(a*Q//1,Q),F(-((-b*Q)//1),Q)
def invariant(M0):
 lo,hi=F(1,4),F(4,5)
 for _ in range(100):
  ranges=[hull(m,lo,hi)for m in M0];lo2,hi2=outer(min(a for a,b in ranges),max(b for a,b in ranges));assert lo<=lo2<=hi2<=hi;lo,hi=lo2,hi2
 assert all(lo<=a<=b<=hi for a,b in (hull(m,lo,hi)for m in M0));return lo,hi
reports=[]
for i in range(len(E)):
 W=[];todo=[(i,'')]
 while todo:
  j,w=todo.pop()
  if len(w)>=L:continue
  for d,k in E[j].items():
   t=w+d
   if k==i:W.append(t)
   else:todo.append((k,t))
 W.sort(key=lambda w:(len(w),w))
 if len(W)<2:continue
 M0=[M(w)for w in W];B=invariant(M0);R=invariant([tr(m)for m in M0]);half=sum(F(1,c*B[1]+d)for a,b,c,d in M0)
 # Exact lower at s=1/2, plus numerical .6 pressure indicator (not a certified value).
 s6=sum(float(1/(c*B[1]+d))**1.2 for a,b,c,d in M0)
 row=dict(state=i,words=len(W),L=L,half=str(half),half_float=float(half),s6=s6,tail=[float(x)for x in B],past=[float(x)for x in R],minlen=min(map(len,W)),maxlen=max(map(len,W)))
 reports.append(row)
 if mode=='all' or mode==str(i):
  path=f'{out}-{i}.graph'
  with open(path,'w')as f:
   print(1,Q,file=f);print('loop'+str(i),*[int(t*Q)for t in (*B,*R)],len(W),file=f)
   for w,m in zip(W,M0):print(0,w,*m,file=f)
print(json.dumps(reports,indent=2))
