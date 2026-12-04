from pathlib import Path
import json,sys,numpy as np
src,out,*controls=sys.argv[1:]
S=Path(src);P=Path(out);P.mkdir(exist_ok=True)
r=(S/'candidate.dat').read_text().splitlines();h=r[0].split();old=int(h[5]);values=sorted({json.loads(Path(control).read_text())['knot']for control in controls})
a=[tuple(map(int,x.split()))for x in r[1:1+old]]
assert old==32
new=[];to=[]
for i,(l,u)in enumerate(a):
 p=[l,*[v for v in values if l<v<u],u]
 new+=list(zip(p,p[1:]));to+=[i]*(len(p)-1)
assert len(new)==old+len(values)
h[5]=str(len(new));(P/'candidate.dat').write_text('\n'.join([' '.join(h),*(' '.join(map(str,t))for t in new),*r[1+old:]])+'\n')
m=json.loads((S/'candidate.json').read_text())
assert m['atomic_bands']==[list(z)for z in a]
m['atomic_bands']=new;m['experimental_refinement']={'type':'exact targeted dyadic cuts','knots':values}
(P/'candidate.json').write_text(json.dumps(m,indent=2)+'\n')
for f in (S/'seed.bin',S/'preference.bin',Path('mid5balance-failure.bits')):
 x=np.fromfile(f,dtype=np.uint8).reshape((-1,old))
 x[:,to].tofile(P/f.name)
