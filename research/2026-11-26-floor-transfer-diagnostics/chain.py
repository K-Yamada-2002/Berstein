"""Exact physical-root census and greedy sufficient interval chain."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import product
import json,sys,bisect
from functools import cache
from roots import read,cfmat
from guard import cap,H
name=sys.argv[1];mask=Path(sys.argv[2]).read_bytes();maxd=int(sys.argv[3]);edge=Q(sys.argv[4])
f,lo,hi,bands,pwb,rows=read(name);n=len(rows);bans=f['forbidden'];pitches=[y for x,y in pwb]
P={v[:k] for v in bans for k in range(len(v))}
I={tuple(k):j for j,k in enumerate(f['geometry'])};mem=len(f['geometry'][0][2])
U=Q('4.472135955')
def key(s):
 if f.get('legacy_ref'):
  return (next(m for m in ('31','3','') if s.endswith(m)),len(s)%2,s[-mem:],
          next(p for k in reversed(range(len(bans[1]))) if s.endswith(p:=bans[1][:k])))
 return max((p for p in P if s.endswith(p)),key=len),len(s)%2,s[-mem:]
F=lambda a,b,c,d,x:(a*x+b)/(c*x+d)
# Rebuild the exact shape hulls independently. The table's dyadic
# enclosure is not sufficient to bind a physical prehistory.
J=(Q(1,4),Q(4,5)) if f.get('legacy_ref') else (Q('0.2637'),Q('0.7914'))
outer=lambda w,Y:tuple(sorted(F(*cfmat(w),x) for x in Y))
base={k:outer(k[0][::-1] if len(k[0])>mem else k[2][::-1],J) for k in I}
sh=base.copy()
seed={k:[] for k in I}
for w in f['seed_words']:
 k=key(w);a,b,c,d=cfmat(w)
 if k in I and base[k][0]<=Q(c,d)<=base[k][1]:seed[k].append((Q(c,d),)*2)
sources={k:[] for k in I}
for k,w in zip(I,f['prototypes']):
 for d in '123':
  if any((k[0]+d).endswith(b) for b in bans):continue
  sources[key(w+d)].append((k,d))
for _ in range(f['shape_steps']):
 d={k:seed[k]+[outer(x,sh[j]) for j,x in sources[k]] for k in I}
 nxt={k:(min(z[0] for z in y),max(z[1] for z in y)) if y else base[k] for k,y in d.items()}
 assert all(sh[k][0]<=a<=b<=sh[k][1] for k,(a,b) in nxt.items())
 sh=nxt
@cache
def side(w):
 k=key(w)
 if k not in I:return None
 i=I[k];a,b,c,d=cfmat(w)
 R,X,Y=rows[i]
 if not sh[k][0]<=Q(c,d)<=sh[k][1]:return None
 assert R[0]<=Q(c,d)<=R[1]
 return i,outer(w,X),outer(w,Y),(1/(c*X[1]+d)**2,1/(c*X[0]+d)**2)
@cache
def grow(w):
 out=[w]
 for x in out:
  if len(x)>=len(w)+maxd:continue
  out.extend(x+d for d in '123' if not any((x+d).endswith(v) for v in bans))
 return [u for u in out if side(u) is not None]
# Broad roots of four digits per arm are enough to collect all
# descendants considered. Geometry and all-position checks are later.
starts=list(map(''.join,product('123',repeat=4)))
A=[(s,*H(s)) for s in starts]
pool={}
for (p,x,y),(q,z,w) in product(A,A):
 if p>q or 3+x+z>U or 3+y+w<edge:continue
 for a,b in product(grow(p),grow(q)):
  i,L,Hh,sc=side(a);j,M,K,tc=side(b)
  l=[3+u+v for u,v in zip(L,M)];r=[3+u+v for u,v in zip(Hh,K)]
  if l[0]>U or r[1]<edge:continue
  for aa,bb,ii,jj,s,t in [(a,b,i,j,sc,tc),(b,a,j,i,tc,sc)]:
   ratio=(t[0]/s[1],t[1]/s[0])
   k=bisect.bisect_right(pitches,ratio[0])-1
   if not 0<=k<len(pwb)-1 or ratio[1]>pwb[k+1][0]:continue
   g=ii*n+jj;off=(g*(hi-lo+1)+k)*len(bands)
   for i,(u,v) in enumerate(bands):
    if not mask[off+i]:continue
    left=l[1]+u*(r[1]-l[1])
    right=l[0]+v*(r[0]-l[0])
    if left>=right or left>U or right<edge:continue
    col=(aa,bb,g,k+lo,i,off+i)
    pool[left,right]=col
print('root band pool',len(pool),flush=True)
top=U
chain=[]
used=set()
passes=0
while True:
 rows=sorted((l,-r,rw) for (l,r),rw in pool.items() if l<top<=r)
 chosen=None
 for l,s,rw in rows:
  if rw in used:continue
  if chosen and chosen[0]<=l:break
  used.add(rw)
  a,b,*_=rw
  lower=max(l,edge)
  bound=cap(bans,a,b,False,lower)
  passes+=1
  l=max(lower,bound)
  if l<top and (not chosen or l<chosen[0]):chosen=(l,-s,rw)
 if not chosen:break
 l,r,rw=chosen
 chain.append([str(l),str(r),*rw])
 print('extension',float(l),float(r),rw,flush=True)
 if l<=edge:break
 top=l
print('final',float(top if not chain else Q(chain[-1][0])),len(chain),passes,flush=True)
Path(name+'.chain.json').write_text(json.dumps({'upper':str(U),'chain':chain,'guard_floor':str(edge)},indent=2)+'\n')
