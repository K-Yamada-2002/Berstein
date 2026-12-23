"""Compare matched Wave baseline and geometric-substate candidate tables."""
from pathlib import Path
import random,sys,json
W=48;D=64;n=22;N=34
w=Path(sys.argv[1]) if len(sys.argv)>1 else Path('work/wave_dual')
def bits(row):
 z=list(map(int,row.split()));u=0
 for l,h in zip(z[::2],z[1::2]):u|=(1<<h)-(1<<l)
 return u
def compare(a,b):
 a=a.read_bytes().splitlines();b=b.read_bytes().splitlines()
 assert len(a)==n*n*2*W and len(b)==N*N*2*W
 u=v=loss=rows=0;gain=[]
 for i in range(n):
  for j in range(n):
   for k in range(2*W):
    ix=(i*n+j)*2*W+k;iy=(i*N+j)*2*W+k;x=bits(a[ix]);y=bits(b[iy])
    u+=x.bit_count();v+=y.bit_count();loss+=(x&~y).bit_count();rows+=bool(x!=y)
    z=y&~x
    for t in range(D):
     if z>>t&1:gain.append((ix,iy,t))
 return dict(rows=n*n*2*W,base_atoms=u,variant_atoms=v,gained=len(gain),lost=loss,changed_rows=rows),gain
out,gain=compare(w/'variant-base.sample',w/'variant.sample');box,_=compare(w/'variant-base.box2',w/'variant.box2')
rng=random.Random(20261223);rng.shuffle(gain);gain=gain[:600]
for label,ii in [('old',0),('new',1)]:
 (w/f'variant-gained-{label}.txt').write_text(''.join(f'{r[ii]} {r[2]} {r[2]+1}\n'for r in gain))
result=dict(sample=out,box2=box)
if (w/'variant-gained-old.log').exists():
 a=[x.split()for x in(w/'variant-gained-old.log').read_text().splitlines()]
 b=[x.split()for x in(w/'variant-gained-new.log').read_text().splitlines()]
 assert len(a)==len(b)==600
 result['one_step']=dict(old_pass=sum(x[3]=='1'for x in a),new_pass=sum(x[3]=='1'for x in b),strict_rescue=sum(x[3]=='0'and y[3]=='1'for x,y in zip(a,b)))
print(json.dumps(result,indent=2))
