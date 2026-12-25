#!/usr/bin/env python3
"""Exact replay of physical-width macro-return certificates. No floating discovery imported."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json,sys,hashlib,itertools
def matrix(w):
 A=(1,0,0,1)
 for d in map(int,w):
  a,b,c,e=A; A=b,a+d*b,e,c+d*e
 return A
def val(M,t):
 a,b,c,d=M
 assert c*t+d>0
 return (a*t+b)/(c*t+d)
def tr(M):a,b,c,d=M;return a,c,b,d
def hsh(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def readgraph(path, bans):
 raw=iter(Path(path).read_text().splitlines());n,U=map(int,next(raw).split());S=[]
 for i in range(n):
  name,a,b,l,h,k=next(raw).split();a,b,l,h=[F(int(x),U)for x in (a,b,l,h)];assert 0<a<b<1 and 0<l<h<1
  E=[]
  for _ in range(int(k)):
   j,w,*v=next(raw).split();j=int(j);M=tuple(map(int,v));assert matrix('' if w=='~' else w)==M
   E.append((j,w,M))
  E.append((i,'-',matrix('')))
  S.append((name,(a,b),(l,h),E))
 assert next(raw,None) is None
 # Direct forbidden-language graph audit from all-2 past. For macro return graph all states
 # may be reached; for full-clock graph starting state0 root. Raw contexts independent.
 P={''}|{w[:i]for w in bans for i in range(1,len(w))}
 def step(s,d):
  t=s+d
  if any(t.endswith(w)for w in bans):raise AssertionError(('forbidden',s,d))
  return max((w for w in P if t.endswith(w)),key=len)
 def scan(s,w):
  for d in w:s=step(s,d)
  return s
 if all(s[0]=='two_hub' or s[0].startswith('hub_') for s in S):
  assert all(not p.endswith('2')or p=='2' for p in P)
  starts=[(i,'2')for i in range(n)]
 else:
  starts=[(0,scan('','2'*20))]
 queue=list(starts);seen=set(queue);edges=0
 for i,p in queue:
  name,B,R,E=S[i]
  for j,w,M in E:
   if w=='-':continue
   t=scan(p,''if w=='~'else w);edges+=1
   if (j,t)not in seen:seen.add((j,t));queue.append((j,t))
   if name.startswith('hub_'):
    k=len(name)-4
    assert S[j][0]=='hub_'+(name[4:]+w)[-k:]
 assert {i for i,t in seen}==set(range(n)),('not all graph states visited',len(seen),n)
 # Exact declared interval invariance for the whole graph, including past shapes.
 zero=[[]for s in S];checks=0
 for i,(name,B,R,E)in enumerate(S):
  for j,w,M in E:
   assert 0<=j<n
   if w=='-':continue
   if w=='~':zero[i].append(j)
   assert all(B[0]<=val(M,x)<=B[1]for x in S[j][1])
   assert all(S[j][2][0]<=val(tr(M),x)<=S[j][2][1]for x in R)
   assert M[0]*M[3]-M[1]*M[2]==(-1)**(0 if w=='~' else len(w))
   checks+=1
 def dfs(i,seen):
  assert i not in seen,'zero-digit cycle'
  for j in zero[i]:dfs(j,seen|{i})
 for i in range(n):dfs(i,set())
 return S,dict(raw_pairs=len(seen),raw_paths=edges,exact_edges=checks)
def bins(path):
 with open(path,'rb')as f:
  A,Q,Z,q0=f.readline().decode().strip().split();A,Q,Z=int(A),int(Q),int(Z);q0=F(q0);body=f.read()
 assert len(body)==2*A*A*Q*Z and set(body)<={0,1}
 return A,Q,Z,q0,[body[i:i+Z]for i in range(0,len(body),Z)]
def merge(V):
 out=[]
 for a,b in sorted(V):
  if a>b:continue
  if out and a<=out[-1][1]:out[-1]=(out[-1][0],max(out[-1][1],b))
  else:out.append((a,b))
 return out
def runs(B):
 a=None
 for i,x in enumerate(B+b'\0'):
  if x and a is None:a=i
  if not x and a is not None:yield a,i;a=None
def exact_test(graph,maskfile,receipt,bans,out=None):
 S,graphinfo=readgraph(graph,bans)
 A,Q,Z,q0,M=bins(maskfile);assert A==len(S)
 cuts=[q0+(1-2*q0)*F(k,Q)for k in range(Q+1)]
 @lru_cache(maxsize=None)
 def E(i,j):
  name,B,R,edges=S[i];dst,w,T=edges[j]
  C=S[dst][1]
  l,h=sorted(val(T,x)for x in C);a,b=B
  p=tuple(tuple((x-a)/(b-a)*(1+r*b)/(1+r*x)for x in (l,h))for r in R)
  rmin,rmax=R
  # Bounding each factor on [rmin,rmax] avoids assuming endpoint maximum.
  L=lambda r:(1+r*a)/(1+r*l)
  H=lambda r:(1+r*b)/(1+r*h)
  v=(h-l)/(b-a)
  return dst,w,p,v*L(rmax)*H(rmin),v*L(rmin)*H(rmax)
 def gid(i,j,s):return (i*A+j)*2+s
 def decode(k):g,q=divmod(k,Q);i,j,s=g//2//A,g//2%A,g%2;return i,j,s,q
 def child(k,record):
  i,j,s,q=decode(k);a,b,cl,ch,zl,zh=record
  ii,wa,L,vLmin,vLmax=E(i,a);jj,wb,R,vRmin,vRmax=E(j,b);assert wa!='-' or wb!='-'
  x,y=cuts[q],cuts[q+1]
  minq=x*vRmin/((1-x)*vLmax+x*vRmin);maxq=y*vRmax/((1-y)*vLmin+y*vRmax)
  assert 0<=cl<ch<=Q and cuts[cl]<=minq<=maxq<=cuts[ch],('ratio',k,record,minq,maxq)
  lodd=wa not in ('~','-') and len(wa)%2;rodd=wb not in ('~','-')and len(wb)%2
  cg=gid(ii,jj,s^lodd^rodd)
  assert 0<=zl<zh<=Z and all(all(M[cg*Q+q][zl:zh])for q in range(cl,ch)),('child mask',k,record)
  t,u=(F(Z-zh,Z),F(Z-zl,Z))if lodd else (F(zl,Z),F(zh,Z))
  if s:R=tuple((1-b,1-a)for a,b in R)
  def p(w):
   return [(1-q)*((1-w)*a+w*b)+q*((1-w)*c+w*d)for (a,b),(c,d),q in itertools.product(L,R,(x,y))]
  return max(p(t)),min(p(u))
 N=len(M);bad=[];total=0;rows=0
 with open(receipt)as f:
  assert int(next(f).strip())==N
  for k in range(N):
   kk,n=map(int,next(f).split());assert kk==k
   V=[]
   for _ in range(n):
    v=list(map(int,next(f).split()));assert len(v)==6
    try:V.append(child(k,v));total+=1
    except AssertionError as e: bad.append((k,str(e)));break
   if bad:break
   U=merge(V);rows+=bool(any(M[k]))
   for l,h in runs(M[k]):
    if not any(a<=F(l,Z)and F(h,Z)<=b for a,b in U):bad.append((k,[l,h],'cover failure'));break
   if bad:break
  if not bad: assert not f.read()
 res=dict(graph=hsh(graph),mask=hsh(maskfile),proof=hsh(receipt),states=A,q=Q,z=Z,retained=sum(map(sum,M)),nonempty_rows=rows,checked_donors=total,bad=bad,**graphinfo)
 print(json.dumps(res,indent=2));assert not bad
 return S,A,Q,Z,q0,M
if __name__=='__main__':
 g,m,p,*b=sys.argv[1:];exact_test(g,m,p,b or ['1312','2131','1313','3131','1113111'])
