from pathlib import Path
from collections import defaultdict,Counter
import struct,json,sys
p=Path(sys.argv[1]); buf=p.read_bytes()
magic,N,W,D,G,S,depth,root,ra,n=struct.unpack_from('<10I',buf);assert magic==0x48535031
P=defaultdict(int); Wn=defaultdict(int); p0=40
def mask(a,b):return ((1<<(b-a))-1)<<a
for k in range(n):
 r,nt,nd=struct.unpack_from('<3I',buf,p0);p0+=12
 for _ in range(nt):
  a,b=struct.unpack_from('<2I',buf,p0);p0+=8;P[r]|=mask(a,b);Wn[r]|=mask(a,b)
 for _ in range(nd):
  j,a,b=struct.unpack_from('<3I',buf,p0);p0+=12;Wn[j]|=mask(a,b)
assert p0==len(buf)
Wn[root]|=mask(ra,ra+1)
rows={r:(q&~P[r]).bit_count() for r,q in Wn.items() if q&~P[r]}
pairs=Counter();ratios=Counter();states=Counter()
for r,m in rows.items():
 b=r//(G*G); k=b%W-W; g=b//W; u,v,s=g//2//N,g//2%N,g%2
 pairs[(u,v,s)]+=m;ratios[k]+=m;states[u]+=m;states[v]+=m
print(json.dumps({'file':p.name,'missing_rows':len(rows),'total_missing':sum(rows.values()),'top10_rows':sorted(rows.items(),key=lambda p:-p[1])[:10],'top20_pairs':pairs.most_common(20),'top20_bins':ratios.most_common(20),'top20_states':states.most_common(20),'top10_pair_fraction':sum(x for _,x in pairs.most_common(10))/sum(rows.values())},indent=2))
