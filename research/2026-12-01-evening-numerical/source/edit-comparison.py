from pathlib import Path
import re,sys,json
f=sys.argv[1]
raw=Path(f+'.dat').read_text().splitlines()
H=raw[0].split();n,e,k0,k1,T,P=map(int,H[1:7])
B=k1-k0+1
parts=[(tuple(map(int,l.split())),l)for l in raw[1+T:1+T+P]]
given={x for x,_ in parts}
ext=json.loads(Path(f+'.json').read_text())['ext']
def q(w):
 a,b=0,1
 for d in map(int,w):a,b=b,a+d*b
 return b
I=[(i,len(w),q(w)) for i,w in enumerate(ext) if 0<len(w)<=7]
new=[]
for i,a,c in I:
 for j,b,d in I:
  if a+b<=5 or a+b>12 or min(a,b)>4 and abs(a-b)>1:continue
  if max(c,d)>4*min(c,d):continue
  if (i,j,0)not in given:new.append((i,j,0))
assert set(new)=={(j,i,z) for i,j,z in new}
H[6]=str(P+len(new))
g=[' '.join(H)]+raw[1:1+T+P]+[' '.join(map(str,p))for p in new]+raw[1+T+P:]
Path('more-moves.dat').write_text('\n'.join(g)+'\n')
print('old',P,'added',len(new))
init=Path('first-read.bin').read_bytes();size=len(init);D=bytearray(size)
for p in ('lower-check.err','middle-check.err'):
 for i,k,T2 in re.findall(r'geometry=(\d+) bin=(-?\d+) types=([\d,]+)',Path(p).read_text()):
  for t in T2.strip(',').split(','):
   j=(int(i)*B+int(k)-k0)*T+int(t)
   assert init[j]
   D[j]=1
assert D.count(1)>0
Path('actual-lost.bin').write_bytes(D)
Path('unpruned.bin').write_bytes(b'\1'*size)
print('test bits',D.count(1))
