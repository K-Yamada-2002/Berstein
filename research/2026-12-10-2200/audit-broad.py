"""Independently check the broad exact periodic nets; no discovery pruning used."""
import concurrent.futures as cf,json,hashlib,sys
from fractions import Fraction as Q
from pathlib import Path

def cfbox(w,n=145):
 s=1<<n;l,h=s//4,(4*s+4)//5
 for c in reversed(w):
  z=int(c)*s;l,h=s*s//(z+h),-(-s*s//(z+l))
 return l,h,s

def shard(job):
 d,r,a,b,s,p=job
 present=set()
 for i,proof in enumerate(r['tried']):
  f=d/f"{r['i']:03}-{i}.txt"
  data=f.read_bytes()
  assert hashlib.sha256(data).hexdigest()==proof['sha256']
  h,*rows=data.splitlines();m=json.loads(h)
  assert (int(m['lo']),int(m['hi']),int(m['scale']),int(m['step']))==(a,b,s,p)
  assert len(rows)==m['got']
  used=set()
  for j,line in enumerate(rows):
   k,x,y=line.split();k=int(k)
   assert k not in used and 0<=k<m['bins'];used.add(k)
   u,v=x.decode(),y.decode()
   W=u[::-1]+'3'+v+'2'*m['pad']
   A,B,C,D=1,0,0,1
   for z in reversed(W):
    d0=int(z);assert d0 in (1,2,3)
    A,B,C,D=d0*A+C,d0*B+D,A,B
   x,y,z,t=A,B,C,D
   trace=x+t;det=(-1)**len(W);assert x*t-y*z==det
   side=z
   for c in W:
    side=min(side,z)
    d0=int(c);x,y,z,t=d0*z+t,z,d0*x+y-d0*(d0*z+t),x-d0*z
   assert (x,y,z,t)==(A,B,C,D)
   v0=(trace*trace-4*det)*s*s
   assert ((a+k*p)*side)**2<v0<((a+(k+1)*p)*side)**2
   if j%max(1,len(rows)//4)==0:
    heights=[]
    for k0,q in enumerate(W):
     if q!='3':continue
     fl,fh,S=cfbox((W[k0+1:]+W[:k0+1])*5);bl,bh,_=cfbox((W[:k0][::-1]+W[k0:][::-1])*5)
     heights.append((3*S+fl+bl,3*S+fh+bh))
    assert max(x[0]for x in heights)*s>(a+k*p)*S
    assert max(x[1]for x in heights)*s<(a+(k+1)*p)*S
  present|=used
 return r['i'],present

def check(d):
 v=json.loads((d/'broad.json').read_text());S=10**18
 l=int(Q(v['L'])*S);h=int(Q(v['H'])*S);p=v['step'];n=v['bins'];R=v['shards'];m=n//len(R)
 assert len(R)*m==n and l+p*n==h
 jobs=[(d,r,l+r['i']*p*m,l+(r['i']+1)*p*m,S,p) for r in R]
 with cf.ProcessPoolExecutor(4)as pool: parts=list(pool.map(shard,jobs))
 assert sorted(i for i,_ in parts)==list(range(len(R)))
 a=sorted(i*m+k for i,X in parts for k in X)
 assert len(a)==v['got']
 if a:
  bound=max([a[0]+1,n-a[-1]]+[j-i+1 for i,j in zip(a,a[1:])])*p
 else: bound=h-l
 print(json.dumps(dict(file=str(d),got=len(a),bins=n,gap_subinterval_upper_grid_units=bound,scale=S),ensure_ascii=False),flush=True)

if __name__=='__main__':
 for p in sys.argv[1:]:check(Path(p))
