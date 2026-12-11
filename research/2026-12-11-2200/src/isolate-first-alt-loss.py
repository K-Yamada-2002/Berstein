"""Minimize a stock-verified set of removed child atoms causing the first alternate loss."""
from pathlib import Path
import os,sys,json,mmap,subprocess as sp,time
from shutil import copyfile
stock=str(Path(sys.argv[1]).resolve())
primary,alt=map(Path,sys.argv[2:4])
d=alt/'candidate.dat'
_,n,e,L,H,T,*_=d.open().readline().split();n,L,H,T=map(int,(n,L,H,T));B=H-L+1
g,k,t=5626,-88,6
Q=json.loads((primary/'changed0.receipt.json').read_text())['fail']
def ix(u):
 i,j,h=u;return (i*B+j-L)*T+h
D=sorted(set(map(tuple,Q)));assert len(D)==8857
label='all'
if len(sys.argv)>4:
 F=sorted(set(map(tuple,json.loads(Path(sys.argv[4]).read_text())['candidate_deletions'])))
 assert F and set(F)<=set(D)
 D=F;label='filtered'
base=primary/'projected.bin';work=alt/('ddmin-'+label+'.child');own=alt/'first-loss.parent'
copyfile(base,work)
cur=set()
with work.open('r+b') as f, mmap.mmap(f.fileno(),0) as m:
 def test(removed):
   global cur
   b=set(removed);ex=cur-b;nx=b-cur
   for i in ex:m[ix(i)]=1
   for i in nx:
      assert m[ix(i)]==1
      m[ix(i)]=0
   cur=b;m.flush()
   T0=time.monotonic()
   z=sp.run([stock,str(d),str(work),str(g),str(g+1),str(own)],capture_output=True,text=True)
   assert z.returncode in (0,1),z.stderr[-200:]
   j=json.loads(z.stdout.splitlines()[-1]);assert j['adopted_rows']==1 and j['failed_cells']==z.returncode
   print(json.dumps(dict(removed=len(b),failed=bool(z.returncode),seconds=round(time.monotonic()-T0,3))),flush=True)
   return z.returncode==1
 assert not test([]) and test(D)
 k0=2
 while len(D)>1:
   survive=[]
   for i in range(k0):
     a=i*len(D)//k0;b=(i+1)*len(D)//k0
     P=D[:a]+D[b:]
     if test(P):survive=P;break
   if survive:D=survive;k0=max(2,k0-1)
   elif k0>=len(D):break
   else:k0=min(len(D),2*k0)
 assert test(D) and all(not test([j for j in D if j!=i])for i in D)
 print(json.dumps(dict(target=[g,k,t],minimal_deletion_set=D,verified_stock=True,
          minimality='one restoration at a time; not minimum cardinality')),flush=True)
work.unlink()
