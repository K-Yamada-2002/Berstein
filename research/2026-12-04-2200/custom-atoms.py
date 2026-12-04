from pathlib import Path
import json,sys,numpy as np
src,out,control=sys.argv[1:]
S=Path(src);P=Path(out);P.mkdir(exist_ok=True)
r=(S/'candidate.dat').read_text().splitlines();h=r[0].split();old=int(h[5]);v=json.loads(Path(control).read_text())['knot']
a=[tuple(map(int,x.split()))for x in r[1:1+old]]
assert old==32
new=[];to=[]
for i,(l,u)in enumerate(a):
 if l<v<u:new += [(l,v),(v,u)];to += [i,i]
 else:new.append((l,u));to.append(i)
assert len(new)==old+1
h[5]=str(len(new));(P/'candidate.dat').write_text('\n'.join([' '.join(h),*(' '.join(map(str,t))for t in new),*r[1+old:]])+'\n')
m=json.loads((S/'candidate.json').read_text())
assert m['atomic_bands']==[list(z)for z in a]
m['atomic_bands']=new;m['experimental_refinement']={'type':'single exact dyadic cut','knot':v}
(P/'candidate.json').write_text(json.dumps(m,indent=2)+'\n')
for f in (S/'seed.bin',S/'preference.bin',Path('mid5balance-failure.bits')):
 x=np.fromfile(f,dtype=np.uint8).reshape((-1,old))
 x[:,to].tofile(P/f.name)
