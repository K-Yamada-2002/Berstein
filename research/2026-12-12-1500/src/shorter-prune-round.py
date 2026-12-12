from pathlib import Path
import sys,json,shutil,numpy as np,hashlib
d=Path(sys.argv[1]);seed,parents,receipt,out=map(lambda x:d/x,sys.argv[2:6])
m=json.loads(receipt.read_text());fail=m['fail'];n,e,l,h,t,_,_=map(int,(d/'candidate.dat').open().readline().split()[1:])
F=np.memmap(seed, dtype=np.uint8,mode='r', shape=(n*n,h-l+1,t))
G=np.memmap(parents,dtype=np.uint8,mode='r',shape=F.shape)
shutil.copyfile(seed,out); R=np.memmap(out,dtype=np.uint8,mode='r+',shape=F.shape)
assert (F.size,R.size,G.size)==(n*n*(h-l+1)*t,)*3
assert len(fail)==len(set(map(tuple,fail)))
removed=[]
for g,k,a in fail:
 assert 0<=g<n*n and l<=k<=h and 0<=a<t and F[g,k-l,a]==G[g,k-l,a]==1
 R[g,k-l,a]=0;removed.append((g*(h-l+1)+k-l)*t+a)
asks=np.memmap(d/'start.demand',dtype=np.uint8,mode='r')
R.flush()
root=[int(q)for q in np.flatnonzero(asks)]
assert len(root)==1
print(json.dumps(dict(removed=len(removed),removed_cells=sum(m['counts']),rows_in=int(F.sum()),rows_out=int(R.sum()),root=root,root_retained=all(R.reshape(-1)[q] for q in root),sha256=hashlib.file_digest(out.open('rb'),'sha256').hexdigest())))
