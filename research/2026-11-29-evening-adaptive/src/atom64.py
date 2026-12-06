from pathlib import Path
import json,sys
src,dst,seed,out=sys.argv[1:];p=Path(src+'.dat').read_text().splitlines()
h=p[0].split();S,L,H,T=map(int,(h[1],h[3],h[4],h[5]))
assert T==32
old=[tuple(map(int,l.split())) for l in p[1:T+1]]; new=[]
for a,b in old:
 assert (a+b)%2==0;c=(a+b)//2;new.extend(((a,c),(c,b)))
h[5]='64';p[0]=' '.join(h);p[1:T+1]=[f'{a} {b}' for a,b in new]
Path(dst+'.dat').write_text('\n'.join(p)+'\n')
Path(dst+'.dat.ratio-grid').write_bytes(Path(src+'.dat.ratio-grid').read_bytes())
d=json.loads(Path(src+'.json').read_text());d['subbands']=new;d['analysis']='exact midpoint refinement of normalized bands'
Path(dst+'.json').write_text(json.dumps(d,indent=2))
r=Path(seed).read_bytes();assert len(r)==S*S*(H-L+1)*T and set(r)<={0,1}
data=bytearray(len(r)*2);data[::2]=r;data[1::2]=r
Path(out).write_bytes(data)
