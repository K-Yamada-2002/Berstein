#!/usr/bin/env python3
"""Independently sample actual canonical local rows and explicitly replay
their reflected certificates on the expanded child-only mask.
Not whole table verification. Reads HSYM2 floating checkpoint format.
"""
import struct,random,argparse,json,hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
from symmetry_exact import SymShape
from hull_check import split
from inverse_fragment_check import row as invrow
def readstate(path):
 with open(path,'rb')as f:
    def take(fmt):
       n=struct.calcsize('<'+fmt);v=f.read(n);assert len(v)==n
       x=struct.unpack('<'+fmt,v);return x[0]if len(x)==1 else x
    assert f.read(5)==b'HSYM2'
    K,gh,A,Q,Z,q,z=take('iQiiidd');n=take('Q');assert n==4*A*A*Q*Z;f.seek(n,1)
    for _ in range(2):n=take('Q');f.seek(8*n,1)
    count=take('Q');meta=[A,Q,Z,q,z,K,10];rng=random.Random(20261224);ordinary=[];n0=0;depmap={}
    for _ in range(count):
       k=take('q');d=take('Q');dep=list(take('q'*d))if d>1 else [take('q')];n=take('Q');P=[]
       for _ in range(n):
          pi,ti,ps,ls=take('iiiQ');P.append((pi,ti,ps,[take('iii')for _ in range(ls)]))
       if not P:depmap[k]=dep
       elif len(dep)<=100 and sum(len(p[-1])for p in P)<=16:
          n0+=1;R=(k,dep,P)
          if len(ordinary)<12:ordinary.append(R)
          else:
             v=rng.randrange(n0)
             if v<12:ordinary[v]=R
    n=take('Q');assert n==len(depmap);inverse=[];n1=0
    for _ in range(n):
       k=take('q');np=take('Q');P=[]
       for _ in range(np):
          pi,ti,ps,nparts=take('iiiQ');V=[]
          for _ in range(nparts):
             a,b,nc=take('iiQ')
             cons=[take('iiqi')for _ in range(nc)]
             d=take('Q');dep=list(take('q'*d))if d>1 else [take('q')]
             V.append((a,b,cons,dep))
          P.append((pi,ti,ps,V))
       deps=depmap[k]
       assert set(deps)=={d for p in P for v in p[3]for d in v[3]}
       if len(deps)<=100 and sum(len(p[3])for p in P)<=24:
          n1+=1;R=(k,deps,P)
          if len(inverse)<12:inverse.append(R)
          else:
             v=rng.randrange(n1)
             if v<12:inverse[v]=R
    assert not f.read(1)
    return meta,ordinary,inverse,n0,n1,count,n

def mirrornode(c,k,node):
 s=c.sym.decode(k)[2];T=c.domain(k);U=c.domain(c.sym.mirror(k));path=[]
 while node>1:path.append(node%4);node//=4
 out=1
 for i in reversed(path):
    T=split(T)[i];V=split(U)
    T0={(c.Q-x,c.Z-y if s else y)for x,y in T};j,=[j for j,R in enumerate(V)if set(R)==T0]
    U=V[j];out=4*out+j
 return out
def mirrorcon(c,con):
 l,r,k,e=con;s=c.sym.decode(k)[2];T=c.domain(k);m=c.sym.mirror(k);U=c.domain(m)
 E={(c.Q-x,c.Z-y if s else y)for x,y in (T[e],T[(e+1)%3])}
 j,=[j for j in range(3)if {U[j],U[(j+1)%3]}==E]
 return r,l,m,j
def check_rows(graph,meta,ordinary,inverse):
 A,Q,Z,q,z,K,sh=meta
 count=0;results=[]
 with TemporaryDirectory()as td:
  p=Path(td)/'submask'
  for mode,R in [('ordinary',ordinary),('inverse',inverse)]:
   for k,dep,P in R:
    p.write_text(f'{A} {Q} {Z} {q} {z} {K} {sh} {len(dep)}\n'+'\n'.join(map(str,dep))+'\n')
    c=SymShape(graph,p)
    try:
       if mode=='ordinary':
          c.row(k,P);c.row(c.sym.mirror(k),[(ti,pi,ps,[(b,a,mirrornode(c,k,n))for a,b,n in V])for pi,ti,ps,V in P])
       else:
          invrow(c,k,P,True)
          M=[(ti,pi,ps,[(b,a,[mirrorcon(c,C)for C in cons],d)for a,b,cons,d in V])for pi,ti,ps,V in P]
          invrow(c,c.sym.mirror(k),M,True)
       ans={'parent':k,'kind':mode,'canonical_and_mirror':True,'pieces':c.child_shape_pieces,'hits':c.hull_hits}
    except AssertionError as e:
       ans={'parent':k,'kind':mode,'canonical_and_mirror':False,'error':str(e)}
    results.append(ans);print(json.dumps(ans),flush=True)
 return results
def main():
 p=argparse.ArgumentParser();p.add_argument('graph');p.add_argument('data');p.add_argument('--state',action='store_true');p.add_argument('--out')
 a=p.parse_args()
 if a.state:
    meta,O,I,n0,n1,n,ninv=readstate(a.data);D={'meta':meta,'ordinary':O,'inverse':I,'ordinary_population':n0,'inverse_population':n1,'checkpoint_rows':n,'checkpoint_inverse_rows':ninv,'checkpoint_sha256':hashlib.sha256(Path(a.data).read_bytes()).hexdigest()}
 else:D=json.loads(Path(a.data).read_text());meta,O,I=D['meta'],D['ordinary'],D['inverse']
 R=check_rows(a.graph,meta,O,I)
 if 'results'in D:assert R==D['results']
 D['results']=R
 print(json.dumps({'paired_local_samples':len(R),'accepted_pairs':sum(x['canonical_and_mirror']for x in R),'whole_mask_verified':False}))
 if a.out:Path(a.out).write_text(json.dumps(D,indent=2)+'\n')
if __name__=='__main__':main()
