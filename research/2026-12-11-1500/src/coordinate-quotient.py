"""Does preserving coordinate data allow exact follower-state merging?"""
import json,sys
from pathlib import Path
p=Path(sys.argv[1])
t=p.read_text().splitlines();_,n,e,L,H,T,P,_=t[0].split();n,e,L,H,T,P=map(int,(n,e,L,H,T,P))
pos=1+T+P+H-L+2; A=[]; E=[]
for i in range(n):
 k=pos+2+int(t[pos+1].split()[-1]); rows=t[pos:k]; edges=t[k:k+e]
 g=edges[0].split()
 assert int(g[0])==i
 A.append(tuple(rows+[' '.join(g[1:])]))
 E.append([None if s=='-1' else (int(s.split()[0]),tuple(s.split()[1:])) for s in edges[1:]])
 pos=k+e
assert pos==len(t)
def palette(rows):
 d={};return [d.setdefault(z,len(d))for z in rows]
C=palette(A); hist=[len(set(C))]
while True:
 N=palette((C[i],tuple(None if z is None else (C[z[0]],z[1])for z in E[i])) for i in range(n))
 hist.append(len(set(N)))
 if C==N:break
 C=N
print(json.dumps(dict(file=str(p),states=n,partition_sizes=hist,quotient=hist[-1])))
