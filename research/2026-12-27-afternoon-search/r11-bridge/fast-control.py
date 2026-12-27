from random import Random
r=Random(20261227);n=0
for D in (16,128,208,2048):
 for _ in range(1000):
  Q=1<<40
  endpoints=sorted(r.randrange(Q+1)for i in range(20))
  U=list(zip(endpoints[::2],endpoints[1::2]))
  endpoints=sorted(r.randrange(D+1)for i in range(20))
  row=list(zip(endpoints[::2],endpoints[1::2]))
  old={z for a,b in row for z in range(a,b)if any(D*l<=z*Q and (z+1)*Q<=D*h for l,h in U)}
  new={z for a,b in row for l,h in U for z in range(max(a,(D*l+Q-1)//Q),min(b,D*h//Q))}
  assert old==new
  n+=1
print(n,'integer-run controls pass')
