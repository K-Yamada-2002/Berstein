"""Exact HINT2 migration under S/T doubling, with optional candidate reopening.

The base states, height grid, ratio bins and physical shape intervals stay
identical. Only the checker subdivision grids change. Every old S shape
sample is exactly an even-index new sample and every old ratio cut is
exactly an even-index new cut. Closed proof blocks from the old chart are
still valid for the same mathematical parameter domains. HINT2 remains
exploratory; independently replay any emitted final table at refined chart.

If reopening a separately validated necessary-mask candidate, only old
absent atoms are added. Clear any stale old wanted bits at absent atoms
before reopening, preserving all current live block dependencies. Restored
candidate history totals are cumulative diagnostics, not fresh proof.
"""
import struct,sys,json
from pathlib import Path
from array import array
src,oldpath,newpath,out=sys.argv[1:5];broad=sys.argv[5] if len(sys.argv)>5 else None
data=Path(oldpath).read_bytes();v=list(map(int,data.split()));N,W,D,T,Q=v[:5];assert T*2<=256
nstates=9*N;off=5+nstates;cuts=v[off:off+W*T+1];rest=v[off+W*T+1:]
assert len(cuts)==W*T+1 and all(a+1<b for a,b in zip(cuts,cuts[1:]))
newcuts=[y for a,b in zip(cuts,cuts[1:]) for y in (a,(a+b)//2)]+[cuts[-1]]
assert newcuts[::2]==cuts and all(a<b for a,b in zip(newcuts,newcuts[1:]))
lines=[f'{N} {W} {D} {2*T} {Q}']+[' '.join(map(str,v[5+9*i:5+9*(i+1)]))for i in range(N)]
lines+=[' '.join(map(str,newcuts))]
if rest:
 assert len(rest) in (N,2*N)
 lines+=[' '.join(map(str,rest[i:i+N]))for i in range(0,len(rest),N)]
newdata=('\n'.join(lines)+'\n').encode();Path(newpath).write_bytes(newdata)
assert list(map(int,newdata.split()))==[N,W,D,T*2,Q]+v[5:off]+newcuts+rest
with open(src,'rb')as f,open(out,'wb')as g:
 def get(fmt):z=f.read(struct.calcsize(fmt));assert len(z)==struct.calcsize(fmt);return struct.unpack(fmt,z)
 def put(fmt,*vals):g.write(struct.pack(fmt,*vals))
 assert f.readline()==b'HINT2\n';g.write(b'HINT2\n')
 old=get('=6i');assert old[:4]==(N,W,D,T);S,depth=old[4:];assert S*2<=128
 put('=6i',N,W,D,T*2,S*2,depth)
 L,=get('=Q');assert f.read(L)==data
 put('=Q',len(newdata));g.write(newdata)
 n,=get('=I');put('=I',n);roots=[get('=2i')for _ in range(n)]
 for r,a in roots:put('=2i',r,a)
 counters=get('=8q');put('=8q',*counters)
 n,=get('=Q');assert n==2*N*N*W;put('=Q',n)
 if not broad:
  # Same candidate, identical row/atom/dependency index domains.
  g.write(f.read())
  print(json.dumps(dict(N=N,W=W,D=D,oldT=T,newT=T*2,oldS=S,newS=S*2,depth=depth,roots=roots,pops=counters[0],reopened=0)))
 else:
  bf=open(broad);stride=(D+63)//64;mask=(1<<64)-1;oldmask=array('Q')
  reopened=0;oldatoms=newatoms=0
  for id in range(n):
   z,=get('=I');ov=get('='+str(2*z)+'i');nv=list(map(int,bf.readline().split()))
   def bits(v):
    b=0;last=-1
    for a,h in zip(v[::2],v[1::2]):
     assert 0<=a<h<=D and last<a;last=h;b|=((1<<(h-a))-1)<<a
    return b
   a,b=bits(ov),bits(nv);assert a&~b==0,(id,'candidate shrunk')
   oldatoms+=a.bit_count();newatoms+=b.bit_count();reopened+=(b&~a).bit_count()
   for k in range(stride):oldmask.append((a>>(64*k))&mask)
   put('=I',len(nv)//2);put('='+str(len(nv))+'i',*nv)
  assert bf.read()=='';bf.close()
  nW,=get('=Q');assert nW==len(oldmask)
  wanted=array('Q');wanted.frombytes(f.read(8*nW));assert len(wanted)==nW
  dropped=0
  for i,a in enumerate(oldmask):dropped+=(wanted[i]&~a).bit_count();wanted[i]&=a
  put('=Q',nW);g.write(wanted.tobytes())
  g.write(f.read())
  print(json.dumps(dict(N=N,W=W,D=D,oldT=T,newT=T*2,oldS=S,newS=S*2,depth=depth,roots=roots,pops=counters[0],old_candidate_atoms=oldatoms,new_candidate_atoms=newatoms,reopened=reopened,stale_demands_cleared=dropped)))
