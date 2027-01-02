"""Synthetic exact combinatorial controls; scored demand need not equal
newest-first. Verify each nonrepair atom is supported by an entire
valid record; no proof geometry is inferred from synthetic records."""
from pathlib import Path
import subprocess,struct,tempfile,random
D=16;R=random.Random(142025)
base=Path.cwd()
def runs(s):
 a=[]
 for z in sorted(s):
  if a and a[-1]==z:a[-1]=z+1
  else:a.extend([z,z+1])
 return a
def fmt(s):return ' '.join(map(str,runs(s)))+'\n'
def readmask(p):
 v=[]
 for l in p.read_text().splitlines():
  a=list(map(int,l.split()));v.append({z for l,h in zip(a[::2],a[1::2])for z in range(l,h)})
 return v
def recfile(path,records):
 with path.open('wb')as f:
  for r,v in sorted(records.items()):
   f.write(struct.pack('<ii',r,len(v)))
   for q in v:f.write(struct.pack('<iiiii',*q))
def verify(live,want,rep,roots,records):
 assert all(a<=b for a,b in zip(want,live))
 assert all(a<=b for a,b in zip(rep,want))
 for r,a,b in roots:assert set(range(a,b))<=want[r]
 for r,w in enumerate(want):
  for z in w-rep[r]:
   ok=False
   for R0 in records:
    ss=[(q,a,b)for q,a,b,l,h in R0.get(r,[])if l<=z<h]
    if ss and all(set(range(a,b))<=want[q] for q,a,b in ss):ok=True;break
   assert ok,(r,z)
def run(live,roots,records):
 with tempfile.TemporaryDirectory()as td:
  P=Path(td);(P/'live').write_text(''.join(map(fmt,live)));(P/'roots').write_text(''.join(f'{r} {a} {b}\n'for r,a,b in roots));dirs=[]
  for i,v in enumerate(records):
   p=P/str(i);p.mkdir();recfile(p/'dep.0',v);dirs.append(str(p))
  ans=[]; outputs=[]
  for b in ['root-repair-mmap','root-repair-newest-memo']:
   subprocess.run([str(base/b),str(P/'live'),str(D),str(P/'roots'),str(P/'want'),str(P/'repair'),*dirs],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
   want=readmask(P/'want');rep=[set()for _ in live]
   for l in (P/'repair').read_text().splitlines():
    r,n,*z=map(int,l.split());assert len(z)==n;rep[r].update(z)
   verify(live,want,rep,roots,records);outputs.append(((P/'want').read_bytes(),(P/'repair').read_bytes()));ans.append((sum(map(len,want)),sum(map(len,rep))))
  assert outputs[0]==outputs[1],outputs;return ans
# first proof uses an unsupported donor, second uses a supported cycle.
x=run([{0},{1},{2},{3}],[(0,0,1)],[{0:[(1,1,2,0,1)]},{0:[(2,2,3,0,1)],2:[(3,3,4,2,3)],3:[(3,3,4,3,4)]}])
assert x==[(2,1),(2,1)],x
print('crafted exact newest-first memo control',x)
better=equal=worse=0
for i in range(200):
 n=R.randrange(3,12);live=[{z for z in range(D)if R.random()<.8}for _ in range(n)]
 if not live[0]:live[0].add(0)
 root=next(iter(live[0]));roots=[(0,root,root+1)]
 records=[]
 for k in range(3):
  q={}
  for r in range(n):
   if R.random()<.1:continue
   v=[]
   for j in range(R.randrange(1,25)):
    t=R.randrange(n);a=R.randrange(D);b=R.randrange(a+1,min(D,a+4)+1);l=R.randrange(D);h=R.randrange(l+1,min(D,l+5)+1);v.append((t,a,b,l,h))
   q[r]=v
  records.append(q)
 a,b=run(live,roots,records)
 if b[1]<a[1]:better+=1
 elif b[1]==a[1]:equal+=1
 else:worse+=1
print(f'200 seeded random byte-identical exact demand/repair controls passed; better/equal/worse {better}/{equal}/{worse}')
