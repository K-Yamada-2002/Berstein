from pathlib import Path
from json import load
import sys
def parse(b):
 m=load(open(b+'.json')); raw=Path(b+'.dat').read_text().splitlines()
 n,e,L,H,T,P=map(int,raw[0].split()[1:7])
 j=1+T+P+H-L+2; pre=raw[1:j]; pairs=[]; sides=[]
 for i in range(n):
  k=j+2+int(raw[j+1].split()[-1])
  sides.append(raw[j:k])
  pairs.append([tuple(map(int,z.split())) for z in raw[k:k+e]])
  j=k+e
 assert j==len(raw)
 return m,n,e,L,H,T,pre,sides,pairs
A,B=map(parse,sys.argv[1:3])
a,n,_,_,_,_,_,ss,ee=A
b,m,_,_,_,_,_,ts,ff=B
assert A[2:7]==B[2:7] and a['ext']==b['ext']
assert all(any(new in old for new in b["additional_bans"]) for old in a["additional_bans"])
d={tuple(x):i for i,x in enumerate(a['copied_base_states'])}
p=sorted({w[:i] for w in a['additional_bans'] for i in range(len(w))}, key=lambda x:(-len(x),x))
M=[d[(s,next(x for x in p if q.endswith(x)))] for s,q in b['copied_base_states']]
lc=0
for i,j in enumerate(M):
 assert ts[i]==ss[j]
 for x,y in zip(ff[i],ee[j]):
  if x[0]>=0:
   assert M[x[0]]==y[0] and x[1:]==y[1:]
   lc+=1
Path(sys.argv[3]).write_text(' '.join(map(str,M))+'\n')
print(f'Projection {m} -> {n} states; verified compatible allowed transitions {lc}')
