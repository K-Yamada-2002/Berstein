"""Refine a HINT2 height grid by integer factor, preserving old intervals
as unions of new atoms and old live block dependencies. Explicitly narrow
the root and drop its old owning block so the refined root can reprove
against old reachable donors before re-running GC. Reopen only listed
fine atoms (known not excluded by the old whole-atom impossibility).
The state remains exploratory: final fixed replay is mandatory.
"""
import struct,sys,json
from pathlib import Path
from array import array
state,chart,newchart,initial,newinitial,newstate,rootrow,oldatom,newatom,reopen=sys.argv[1:]
rootrow,oldatom,newatom=map(int,(rootrow,oldatom,newatom));m=2
data=Path(chart).read_bytes();v=list(map(int,data.split()));N,W,D,T,Q=v[:5];newD=D*m;assert newatom//m==oldatom
lines=data.decode().splitlines();lines[0]=f'{N} {W} {newD} {T} {Q}';newdata=('\n'.join(lines)+'\n').encode()
assert list(map(int,newdata.split()))==v[:2]+[newD]+v[3:]
Path(newchart).write_bytes(newdata)
with open(initial)as f,open(newinitial,'w')as g:
 for line in f:g.write(' '.join(str(m*x)for x in map(int,line.split()))+'\n')
extra={}
for l in open(reopen):
 r,a=map(int,l.split());assert 0<=r<2*N*N*W and 0<=a<newD
 extra.setdefault(r,set()).add(a)
oldstride=(D+63)//64;newstride=(newD+63)//64;M=(1<<64)-1
def flatten(runs):return tuple(x for z in runs for x in z)
def make_runs(b):
 out=[]
 while b:
  a=(b&-b).bit_length()-1;k=a
  while b>>k&1:k+=1
  out.append((a,k));b&=~(((1<<(k-a))-1)<<a)
 return out
def bitmask(v):
 out=0;last=-1
 for a,b in zip(v[::2],v[1::2]):
  assert 0<=a<b and last<a;last=b;out|=((1<<(b-a))-1)<<a
 return out
with open(state,'rb')as f,open(newstate,'wb')as g:
 def get(t):z=f.read(struct.calcsize(t));assert len(z)==struct.calcsize(t);return struct.unpack(t,z)
 def put(t,*v):g.write(struct.pack(t,*v))
 assert f.readline()==b'HINT2\n';g.write(b'HINT2\n')
 old=get('=6i');assert old[:4]==(N,W,D,T);S,depth=old[4:]
 put('=6i',N,W,newD,T,S,depth);n,=get('=Q');assert f.read(n)==data
 put('=Q',len(newdata));g.write(newdata)
 n,=get('=I');roots=[get('=2i')for _ in range(n)];assert roots==[(rootrow,oldatom)]
 put('=I',1);put('=2i',rootrow,newatom)
 counters=list(get('=8q'));counter_pos=g.tell()
 # Cumulative atom-valued counters scale with the grid; exact new state
 # count of live proved atoms is patched after block migration.
 for k in (3,4,5,6,7):counters[k]*=m
 put('=8q',*counters)
 nr,=get('=Q');assert nr==2*N*N*W;put('=Q',nr)
 oldmasks=array('Q');reopened=0;candidate=0
 for r in range(nr):
  n,=get('=I');oldrow=get('='+str(2*n)+'i')
  oldbits=bitmask(oldrow)
  for k in range(oldstride):oldmasks.append((oldbits>>(64*k))&M)
  scaled=tuple(m*x for x in oldrow)
  if r in extra:
   b=bitmask(scaled)
   for a in extra[r]:
    if not b>>a&1:b|=1<<a;reopened+=1
   scaled=flatten(make_runs(b))
  candidate+=sum(b-a for a,b in zip(scaled[::2],scaled[1::2]))
  put('=I',len(scaled)//2);put('='+str(len(scaled))+'i',*scaled)
 nW,=get('=Q');assert nW==nr*oldstride
 wanted=array('Q');wanted.frombytes(f.read(8*nW));assert len(wanted)==nW
 put('=Q',nr*newstride);newwanted=array('Q');stale=0;wantcount=0
 for r in range(nr):
  b=0
  for k in range(oldstride):
   a=wanted[r*oldstride+k];mask=oldmasks[r*oldstride+k];stale+=(a&~mask).bit_count()
   b|=(a&mask)<<(64*k)
  c=0
  while b:
   a=(b&-b).bit_length()-1;b&=b-1;c|=((1<<m)-1)<<(m*a)
  if r==rootrow:c|=1<<newatom
  wantcount+=c.bit_count()
  for k in range(newstride):newwanted.append((c>>(64*k))&M)
 g.write(newwanted.tobytes())
 n,=get('=Q');pending=[get('=i')[0]for _ in range(n)]
 pending=[rootrow]+[r for r in pending if r!=rootrow]
 put('=Q',len(pending));put('='+str(len(pending))+'i',*pending)
 nb,=get('=Q');blockpos=g.tell();put('=Q',0);kept=dropped=proved=oldproof=0
 for k in range(nb):
  r,=get('=i');n,=get('=I');target=get('='+str(2*n)+'i');nd,=get('=Q')
  deps=[get('=3i')for _ in range(nd)]
  scale_count=m*sum(b-a for a,b in zip(target[::2],target[1::2]));oldproof+=scale_count
  if r==rootrow and any(a<=oldatom<b for a,b in zip(target[::2],target[1::2])):
   dropped+=1;continue
  kept+=1;proved+=scale_count
  put('=i',r);put('=I',n);put('='+str(2*n)+'i',*(m*a for a in target))
  put('=Q',nd)
  for z,a,b in deps:put('=3i',z,m*a,m*b)
 assert f.peek(1)==b'' if hasattr(f,'peek') else not f.read(1)
 assert counters[4]==oldproof
 counters[4]=proved;counters[2]+=dropped
 end=g.tell();g.seek(counter_pos);put('=8q',*counters);g.seek(blockpos);put('=Q',kept);g.seek(end)
 print(json.dumps(dict(N=N,W=W,oldD=D,newD=newD,T=T,S=S,depth=depth,oldroot=roots,newroot=[rootrow,newatom],pops=counters[0],candidate_atoms=candidate,reopened_fine_atoms=reopened,stale_demands_cleared=stale,live_blocks=kept,dropped_root_blocks=dropped,proved_atoms=proved,wanted=wantcount,pending=len(pending))))
