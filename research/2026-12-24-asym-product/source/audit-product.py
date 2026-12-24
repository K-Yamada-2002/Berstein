"""Independent active-prefix and rational old-envelope chart audit of candidate."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,hashlib
P=Path(sys.argv[1]);base=Path(sys.argv[2]);m=json.load(open(P/'map.json'))
t=list(map(int,(P/'chart').read_text().split()));n,w,d,k,Q=t[:5];old=list(map(int,(base/'chart').read_text().split()));N,W,D,K,U=old[:5]
assert (w,k,Q)==(W,K,U)and d==D*m['fine']and n==len(m['groups'])
r=[t[5+9*i:5+9*(i+1)]for i in range(n)];o=[old[5+9*i:5+9*(i+1)]for i in range(N)]
cuts=t[5+9*n:5+9*n+w*k+1];assert cuts==old[5+9*N:5+9*N+W*K+1]
part=t[-n:];op=old[-N:]
geom=(P/'geometry.mask').read_text().split();assert int(geom[0])==n
orig=m['old_geom'];mp={}
for i,group in enumerate(m['groups']):
 for a,p in group:assert a==orig[i]and (a,p)not in mp;mp[a,p]=i
 assert r[i][3:]==o[orig[i]][3:]
 assert geom[1+i]==''.join('1'if x>=0 else '0'for x in o[orig[i]][:3])
 assert m['edges'][i]==r[i][:3]+[part[i]]
B=set(m['bans']);pre={''}|{v[:k]for v in B for k in range(1,len(v))}
def step(A,d):
 X={p+d for p in A}
 return None if X&B else frozenset({''}|(X&pre))
def scan(w):
 A=frozenset({''})
 for d in w:A=step(A,d);assert A is not None
 return A
# Roots' old geometry indices are fixed by the independently checked old chart binding.
roots=[(orig[i],scan(w))for i,w in zip(m['roots'],('111111','1231'))]
assert [mp[i,max(A,key=len)]for i,A in roots]==m['roots']
todo=list(roots);seen=set(todo);checked=0
for i,A in todo:
 h=mp[i,max(A,key=len)];out=[]
 for k0,j in enumerate(o[i][:3],1):
  C=step(A,str(k0))if j>=0 else None
  if C is None:out.append(-1);continue
  z=(j,C);out.append(mp[j,max(C,key=len)])
  if z not in seen:seen.add(z);todo.append(z)
 assert out==r[h][:3],(i,A,h,out,r[h])
 j=op[i] if all(v>=0 for v in out) else -1
 if j>=0:
  z=(j,A);assert part[h]==mp[j,max(A,key=len)]
  if z not in seen:seen.add(z);todo.append(z)
 else:assert part[h]<0
 checked+=4
assert {(i,max(A,key=len))for i,A in seen}==set(mp)
# Shape box proof from all state histories of K=6 consumed digits and early roots.
shape=(P/'shape.mask').read_text().split();assert shape[:2]==[str(n),'16'];bits=shape[2:];assert len(bits)==n
boxes=[(F(s[3],Q),F(s[4],Q))for s in r]
def image(z,d):return 1/(d+z[1]),1/(d+z[0])
def inside(i,z):
 a,b=boxes[i];return a<=z[0]<=z[1]<=b
def covered(i,z):
 assert inside(i,z);a,b=z
 for j,c in enumerate(bits[i]):
  if c=='0':continue
  l=F(r[i][3]+(r[i][4]-r[i][3])*j//16,Q);h=F(r[i][3]+(r[i][4]-r[i][3])*(j+1)//16,Q)
  if l<=a<=h:
   a=max(a,h)
   if a>=b:return True
 return False
for i,s in enumerate(r):
 for d,j in enumerate(s[:3],1):
  if j>=0:assert inside(j,image(boxes[i],d))
 if part[i]>=0:assert inside(part[i],boxes[i])
def paths(i,z,k):
 if k==0:
  assert covered(i,z)
  if part[i]>=0:assert covered(part[i],z)
  return 1
 return sum(paths(j,image(z,d),k-1)for d,j in enumerate(r[i][:3],1)if j>=0)
hist=sum(paths(i,boxes[i],6)for i in range(n));early=0
for i,w0 in zip(m['roots'],('111111','1231')):
 z=F(0)
 for v in w0:z=1/(int(v)+z)
 for k0 in range(6):early+=paths(i,(z,z),k0)
# Exact transferred old candidate rows, no new geometry assumptions.
data=(base/'rows').read_bytes().splitlines();assert len(data)==2*N*N*W
FINE=m['fine'];scaled=[(' '.join(str(int(v)*FINE)for v in l.split())).encode()for l in data]
cnt=0
with (P/'rows').open('rb')as f:
 for i in orig:
  for j in orig:
   a=2*(i*N+j)*W
   for l in scaled[a:a+2*W]:
    assert f.readline().strip()==l;cnt+=1
 assert not f.read(1)
assert cnt==2*n*n*w
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
print(json.dumps(dict(states=n,reachable_raw=len(seen),transition_checks=checked,shape_paths=hist,early=early,candidate_rows=cnt,chart_sha256=h(P/'chart'),shape_sha256=h(P/'shape.mask'),rows_sha256=h(P/'rows')),indent=2))
