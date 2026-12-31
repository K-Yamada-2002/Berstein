from chain_escape import *
import sys
rmax=int(sys.argv[1]);N=int(sys.argv[2])
lo=F('4.126042578828871934106');hi=F('4.126042578828871934268')
for j in range(N):
 a=lo+(hi-lo)*j/N;b=lo+(hi-lo)*(j+1)/N
 for r in range(5,rmax+1):
  res=scan(a,b,r,N=150000)
  if res['found']:break
 res.update(j=j,window=[str(a),str(b)])
 print(json.dumps(res),flush=True)
