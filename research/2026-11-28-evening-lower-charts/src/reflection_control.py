"""Count disagreement under swap sides and map k to -k-1; no proof transfer."""
from pathlib import Path
import json,sys
d,old,new=sys.argv[1:4]
h=Path(d).open().readline().split()
S,_,L,H,T=map(int,h[1:6]);B=H-L+1
A=Path(old).read_bytes(); Z=Path(new).read_bytes(); dims=len(A)==len(Z)==S*S*B*T
assert dims
Js=sorted({-k-1 for k in range(L,H+1)} & set(range(L,H+1)))
one_a=[0,0]
one_z=[0,0]
one_s=[0,0]
near=[]
for i in range(S):
 for j in range(S):
  g=i*S+j; g1=j*S+i
  for k in Js:
   if (i,j,k)>(j,i,-k-1): continue
   a=(g*B+k-L)*T
   b=(g1*B-k-1-L)*T
   before=[A[a+t]^A[b+t] for t in range(T)]
   after=[Z[a+t]^Z[b+t] for t in range(T)]
   if max(before+after):
    before,after=sum(before),sum(after)
    group=int(abs(k)>40)
    one_a[group]+=before;one_z[group]+=after
    one_s[group]+=sum(1 for t in range(T)if Z[a+t] and Z[b+t])
    if not before and after:near.append((g,k,g1,-k-1,after))
print(json.dumps(dict(shape=[S,B,T],before=one_a,after=one_z,grown=sorted(near,key=lambda x:-x[-1])[:24],
   new_asymmetric_cells=len(near),mirrored_pair_count=S*S*len(Js)//2,boundary_bins=sorted(set(range(L,H+1))-set(Js)))))
