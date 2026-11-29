from pathlib import Path
from fractions import Fraction
import sys,json
old,new,inp,out=sys.argv[1:]
p=Path(old+'.dat').read_text().splitlines()
m=json.loads(Path(old+'.json').read_text());a=p[0].split()
S,E,L,H,T,P=map(int,a[1:7]);assert L==-H and a[0]=='FREIMAN_DYADIC_GRAPH_V1'
B=H-L+1; n=B-1;J=1+T+P
pairs=set(tuple(map(int,r.split()))for r in p[1+T:1+T+P])
assert pairs=={(b,a,c)for a,b,c in pairs}
del p[J+B]
a[4]=str(H-1);p[0]=' '.join(a)
Path(new+'.dat').write_text('\n'.join(p)+'\n')
m['mirror']={'source_width':H,'ratio_bins':[L,H-1]};Path(new+'.json').write_text(json.dumps(m,indent=2)+'\n')
r=Path(inp).read_bytes();assert len(r)==S*S*B*T
z=bytearray(S*S*n*T);orbits=disparity=0
for g in range(S*S):
 i,j=divmod(g,S); gg=j*S+i
 for k in range(n):
  h=n-1-k
  if (g,k)>(gg,h):continue
  orbits+=1;u=(g*B+k)*T;v=(gg*B+h)*T
  a,b=(g*n+k)*T,(gg*n+h)*T
  c=bytes([x&y for x,y in zip(r[u:u+T],r[v:v+T])])
  disparity+=sum(x!=y for x,y in zip(r[u:u+T],r[v:v+T]))
  z[a:a+T]=z[b:b+T]=c
assert orbits*2==S*S*n
Path(out).write_bytes(z)
print(json.dumps(dict(orbits=orbits,input_rows=r.count(1),seed_rows=z.count(1),quarantined_asymmetric_bits=disparity)))
