from pathlib import Path
from collections import Counter
import sys
D=[]
for line in Path(sys.argv[1]).read_text().splitlines():
 try:g,k,t,l,r,rho,count,n,*ends=map(int,line.split(' / ')[0].split())
 except ValueError:continue
 for a,b in zip(ends[::2],ends[1::2]):D.append((g,k,t,l,r,rho,(a+b)//2,b-a))
D.sort(key=lambda x:-x[-1])
K=Counter();A=[]
for z in D:
 if K[z[0]]>=8:continue
 K[z[0]]+=1; A.append(z[:-1])
assert D
Path(sys.argv[2]).write_text('\n'.join(' '.join(map(str,z))for z in A)+'\n')
print(len(D),len(A),K)
