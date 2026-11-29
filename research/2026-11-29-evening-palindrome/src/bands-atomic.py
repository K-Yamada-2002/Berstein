from pathlib import Path
import json,sys
src,dst=sys.argv[1:3]
p=Path(src+'.dat').read_text().splitlines();m=json.loads(Path(src+'.json').read_text())
h=p[0].split();T=int(h[5]);D=1<<48
old=[tuple(map(int,x.split())) for x in p[1:T+1]]
K=sorted({x for row in old for x in row})
assert K[0]==0 and K[-1]==D and 2<len(K)<=65
new=list(zip(K,K[1:]));h[5]=str(len(new))
p[0]=' '.join(h);p[1:T+1]=[f'{a} {b}' for a,b in new]
Path(dst+'.dat').write_text('\n'.join(p)+'\n')
m['experimental_reason']='elementary actual intervals, union within each ratio bin then intersection'
m['source_bands']=old;m['atomic_bands']=new
Path(dst+'.json').write_text(json.dumps(m,indent=2)+'\n')
if len(sys.argv)==4:
 mask=Path(sys.argv[3]).read_bytes()
 assert len(mask)%T==0
 bits=[sum(1<<j for j,(u,v) in enumerate(new) if a<=u<v<=b) for a,b in old]
 Q=bytearray()
 for row in range(0,len(mask),T):
  accum=0
  for j in range(T):
   if mask[row+j]:accum|=bits[j]
  Q.extend((accum>>j)&1 for j in range(len(new)))
 Path(dst+'.seed.bin').write_bytes(Q)
