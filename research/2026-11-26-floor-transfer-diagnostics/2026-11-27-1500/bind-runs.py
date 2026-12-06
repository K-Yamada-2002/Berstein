"""Census of physically attachable rows. Partial donor masks are diagnostic."""
from roots import read,cfmat
from fractions import Fraction as F
from functools import cache
import sys, bisect,itertools,json,os
from pathlib import Path
name,mask,mode,deep=sys.argv[1:5];deep=int(deep)
m,lo,hi,bands,cuts,rows=read(name);n=len(rows);B=hi-lo+1;nt=len(bands)
raw=Path(mask).read_bytes();assert len(raw)==n*n*B*nt
bad=m['forbidden'];P={w[:k] for w in bad for k in range(len(w))}
keylist={tuple(k):i for i,k in enumerate(m['geometry'])};memory=len(m['geometry'][0][-1])
def key(s):return max((p for p in P if s.endswith(p)),key=len),len(s)%2,s[-memory:]
def cfw(w,A):
 a,b,c,d=cfmat(w);return sorted((a*x+b)/(c*x+d) for x in A)
def valid(w):return all(f not in w for f in bad)
@cache
def physical(w):
 i=keylist.get(key(w))
 if i is None:return None
 r,X,Y=rows[i];a,b,c,d=cfmat(w)
 if not r[0]<=F(c,d)<=r[1]:return None
 return i,cfw(w,X),cfw(w,Y),(1/(c*X[1]+d)**2,1/(c*X[0]+d)**2)
def words(w):
 all=[w]
 for a in all:
  if len(a)>=len(w)+deep:continue
  all.extend(a+d for d in '123' if valid(a+d))
 return all
J=(F(5,19),F(19,24))
if mode=='golden':
 outer=[('1111111','1111111')];low,top,high=map(F,('4.235975','4.236318','4.236318'))
else:
 outerwords=[''.join(w) for w in itertools.product('123',repeat=4)]
 H=[(w,*cfw(w,J)) for w in outerwords if valid(w)]
 low,top,high=map(F,('4.46467619','4.468395306','4.4685') if mode=='five' else ('4.44537','4.468395306','4.4685') if mode=='seven' else ('4.4577','4.4582','4.45925') if mode=='seven-focus' else ('4.45827','4.4583','4.45832') if mode=='seven-narrow' else ('4.468395306','4.47197','4.472135955'))
 if os.environ.get('BIND_EXACT_RANGE'):
  low,high=map(F,os.environ['BIND_EXACT_RANGE'].split(','));top=high
 outer=[(u,v) for (u,a,b),(v,c,d) in itertools.product(H,H) if u<=v and 3+a+c<=high and 3+b+d>=low]
upper_cuts=[b for a,b in cuts]
cur=set()
for L,R in outer:
 for a,b in itertools.product(words(L),words(R)):
  if L==R and a>b:continue
  u,v=physical(a),physical(b)
  if u is None or v is None:continue
  i,x,y,s=u;j,z,w,t=v;g=i*n+j
  X=[3+p+q for p,q in zip(x,z)];Y=[3+p+q for p,q in zip(y,w)]
  if X[0]>high or Y[1]<low:continue
  r,t=(F(1),F(1)) if a==b else (t[0]/s[1],t[1]/s[0])
  k=bisect.bisect_right(upper_cuts,r)-1
  bins=[k]
  if k>=1 and r==t==cuts[k][0]==cuts[k][1]:bins.append(k-1)
  for k in bins:
   if not 0<=k<B or t>cuts[k+1][0]:continue
   p=(g*B+k)*nt
   e=0
   while e<nt:
    if not raw[p+e]:
     e+=1;continue
    f=e
    while f+1<nt and raw[p+f+1] and bands[f][1]==bands[f+1][0]:f+=1
    h,l=bands[e][0],bands[f][1]
    A=X[1]*(1-h)+Y[1]*h;Z=X[0]*(1-l)+Y[0]*l
    if A<Z and A<=high and Z>=low:cur.add((max(A,low),min(Z,high),a,b,g,k+lo,e,p+e,f))
    e=f+1

components=[]
for piece in sorted(cur):
 a,b,*_=piece
 if components and a<=components[-1][1]:components[-1][1]=max(b,components[-1][1])
 else:components.append([a,b])
rank=sorted(components,key=lambda x:x[1]-x[0],reverse=True)
print(json.dumps(dict(mode=mode,deep=deep,pieces=len(cur),components=len(components),largest=[[float(a),float(b)]for a,b in rank[:10]],touch=[[float(a),float(b)] for a,b in rank if a<=top<=b])))
if len(sys.argv)>5:
 Path(sys.argv[5]).write_text(json.dumps([[str(a),str(b),*p]for a,b,*p in sorted(cur)],indent=2)+'\n')
