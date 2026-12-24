"""Independently verify the nine-context relaxation of X and Y strict
containment in Hazel; exact all-edge maximum and memory-length obstruction."""
import runpy,json,subprocess
from fractions import Fraction as F
from pathlib import Path
from scan import align
rows=list(map(json.loads,open('deeper.jsonl')))
r=next(x for x in rows if x['type']=='max');end=rows[-1]
u=end['u'];c=end['ctx'];mask=r['mask'];assert mask==510 and end['safe']==256 and end['unsafe']==1 and len(c)==9
base=set(rows[0]['base']);hazel=base-{u,u[::-1]};Y=r['bans'];assert len(Y)==13 and set(hazel)<=set(Y);extra=sorted(set(Y)-hazel)
assert extra==['1321121311231','1321131211231'] and all(any(v in w for v in base)for w in Y)
t=F(rows[0]['threshold']);Q=1<<60
maxes=runpy.run_path('exact-result.py')
z=maxes['calculate'](Y)
Path('deeper-exact.json').write_text(json.dumps(z,indent=2)+'\n')
s=maxes['calculate'](sorted(hazel));L,P=s['left'],s['right'];marker=str(s['digit'])
def windows(k):
 z=(L[0]+L[1]*k)[::-1]+marker+P[0]+P[1]*k
 return sorted({z[i:i+12]for i in range(len(z)-11)})
w=windows(4);assert w==windows(5)==windows(9)
allctx=sorted({min(w,w[::-1]) for v in (u,u[::-1])for a in '123'for b in '123' for w in(a+v+b,)})
bad_bans=align(hazel|{z for i,v in enumerate(c)if i!=0 for z in(v,v[::-1])})
cases=[
 ('remaining-contexts',sorted(hazel),allctx,[int(v in c)for v in allctx],None),
 ('max510',Y,c,[int(mask>>i&1)for i in range(len(c))],True),
 ('unsafe1',bad_bans,[c[0]],[1],False),
 ('strict-old',sorted(base),[u],[0],None),
 ('strict-new',Y,[u]+extra+w,[1]+[0]*2+[1]*len(w),True),
 ('strict-hazel',sorted(hazel),extra,[1,1],False),
]
inp=''.join(f'{n} {len(b)} {len(q)} 32 '+' '.join(b+q)+'\n' for n,b,q,_,_ in cases)
Path('deeper-independent-input.txt').write_text(inp)
out=subprocess.run(['./independent'],input=inp,text=True,capture_output=True,check=True).stdout
for case,line in zip(cases,out.splitlines()):
 name,b,queries,e,safe=case;n,v,a,l,h,*q=line.split();assert n==name and list(map(int,q))==e
 l,h=F(int(l),Q),F(int(h),Q);assert l<=h
 if safe==True:assert h<t
 if safe==False:assert l>t
 print(json.dumps(dict(case=name,vertices=int(v),edges=int(a),lower=str(l),upper=str(h),dec=[float(l),float(h)],queries=dict(zip(queries,map(int,q))),safe=safe)),flush=True)
assert F(s['lower'])>t
