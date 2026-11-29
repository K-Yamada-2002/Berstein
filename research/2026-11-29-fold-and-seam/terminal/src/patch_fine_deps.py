from pathlib import Path
import sys,json,subprocess,os
from itertools import groupby
f,d,coarse,fine,trace,parent,out=map(Path,sys.argv[1:])
A=bytearray(coarse.read_bytes());S=fine.read_bytes()
assert len(A)==len(S)==16**2*562*32
D=2**48
changed=set()
for z in trace.read_text().splitlines():
 if not z.startswith('{'):continue
 x=json.loads(z)
 if 'path' not in x or x['type'] not in (6,7):continue
 for _,_,g,lo,hi,a,b in x['path']:
  assert a%(D//32)==b%(D//32)==0
  for k in range(lo,hi+1):
   for t in range(a//(D//32),b//(D//32)):
    i=(g*562+k+280)*32+t;assert S[i]==1
    if not A[i]:changed.add(i)
for i in changed:A[i]=1
cs=len(changed)
def check(g,k,query):
 out.write_bytes(A)
 z=subprocess.run([str(f),str(d),str(out),str(g),str(g+1),str(query)],env=dict(os.environ,AUDIT_BIN_LO=str(k),AUDIT_BIN_HI=str(k+1)),capture_output=True,text=True,timeout=30)
 assert z.returncode in (0,1),z.stderr
 return z.returncode==0,z.stderr
ok,e=check(139,33,parent);assert ok,e
for i in sorted(changed):
 A[i]=0
 if not check(139,33,parent)[0]:A[i]=1
else:assert check(139,33,parent)[0]
final=[]
for i in sorted(changed):
 if A[i]:
  row,t=divmod(i,32);g,k=divmod(row,562);final.append((i,g,k-280,t))
Q=bytearray(len(A))
for i,g,k,t in final:Q[i]=1
q=out.with_suffix('.new-parents.bin');q.write_bytes(Q)
passes=[(g,k,*check(g,k,q)) for g,k in sorted({(g,k)for _,g,k,_ in final})]
print(json.dumps(dict(first_added=cs,greedy_restored=final,successors=passes),indent=2))
