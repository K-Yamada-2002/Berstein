"""Discovery-only fill of bounded one/two-bin holes, and monotone checkpoint lift."""
from pathlib import Path
import hashlib,struct,subprocess as sp,sys,json
import numpy as np
target=Path(sys.argv[1]); P=target/'projected.bin'
n,l,h,t=map(int,[(m:=(target/'candidate.dat').open().readline().split())[k]for k in (1,3,4,5)])
k=h-l+1;N=n*n*k*t
A=np.memmap(P, dtype=np.uint8,mode='r',shape=(n*n,k,t));B=np.memmap(target/'filled.bin',dtype=np.uint8,mode='w+',shape=A.shape)
cnt=[0]*3; hist={}
for i in range(n*n):
 a=A[i];b=B[i];assert a.max()<=1;np.copyto(b,a)
 one=a[:-2]&~a[1:-1]&a[2:];b[1:-1]|=one
 two=a[:-3]&~a[1:-2]&~a[2:-1]&a[3:]
 b[1:-2]|=two;b[2:-1]|=two
 cnt[0]+=int(a.sum());cnt[1]+=int(one.sum());cnt[2]+=int(two.sum())*2
 c=int(b.sum()-a.sum())
 if c:hist[str(i)]=c
assert int(np.count_nonzero(B))==sum(cnt)
B.flush();F=B.reshape(-1)
z=sp.Popen(['zstd','-qdc',str(target/'resume22-in.zst')],stdout=sp.PIPE)
w=sp.Popen(['zstd','-q','-2','-o',str(target/'filled-in.zst')],stdin=sp.PIPE)
head=z.stdout.read(24);assert struct.unpack('<QQQ',head)==(0x53434f5045303031,N,t)
w.stdin.write(head)
for i in range(0,N,1<<20):
 k=min(N-i,1<<20);x=np.frombuffer(z.stdout.read(k),dtype=np.uint8);assert len(x)==k
 a=A.reshape(-1)[i:i+k];b=F[i:i+k];assert np.array_equal(x,a)
 w.stdin.write((x|b).tobytes())
H=hashlib.sha256()
while data:=z.stdout.read(1<<20):
 H.update(data);w.stdin.write(data)
assert z.wait()==0
w.stdin.close();assert w.wait()==0
j=dict(original=cnt[0],one_bin_added=cnt[1],two_bin_added=cnt[2],output=sum(cnt),geometries_touched=len(hist),unchanged_tail_sha256=H.hexdigest(),rescued=[int(F[i])for i in [76928423,76928424]])
print(json.dumps(j))
