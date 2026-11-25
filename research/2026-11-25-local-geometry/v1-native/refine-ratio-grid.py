"""Split only q-root scale bins; reuse provisional bitset on the subdivisions."""
from fractions import Fraction as F
from math import floor,ceil
from pathlib import Path
import json,sys
if len(sys.argv) not in (4,5):raise SystemExit('usage: refine-ratio-grid.py w17 prefix initial.bin [physical]')
source,out,mask=sys.argv[1:4]
mode=sys.argv[-1] if len(sys.argv)==5 else 'quarter'
assert mode in ('quarter','physical')
m=json.load(open(source+'.json'));n=m['width'];ratio=F(m['pitch'])
S=len(m['geometry']);G=S*S;T=m['grid'];B=2*n+1
lines=Path(source+'.dat').read_text().splitlines()
magic,side,ext,ll,hh,types,ps,root=lines[0].split();a=1+int(types)+int(ps)
assert (int(ll),int(hh),int(side))==(-n,n,S) and int(types)==T
cut=[ratio**i for i in range(-n,n+2)]
Q=2**48
dy=lambda x:f'{floor(Q*x)} {ceil(Q*x)}'
assert lines[a:a+B+1]==list(map(dy,cut))
raw=Path(mask).read_bytes()
assert len(raw)==G*B*T and set(raw)<={0,1}
indices={-33,-23};wanted={}
for W in m['root']:
 if not W or not W['bins']:continue
 [i]=W['bins'];assert i in indices
 l,h=cut[i+n:i+n+2]
 u,v=map(F,W['ratio_interval'])
 if mode=='quarter':wanted[i]=[l+(h-l)*F(k,4) for k in range(5)]
 else:
  m0=64
  j=floor(m0*(u-l)/(h-l))
  assert j==floor(m0*(v-l)/(h-l)) and 0<j<m0-1
  wanted[i]=[l,l+(h-l)*F(j,m0),l+(h-l)*F(j+1,m0),h]
for i,W in list(wanted.items()):
 wanted[-1-i]=[1/x for x in W[::-1]]
cuts=[];parents=[]
for i,(l,h) in enumerate(zip(cut,cut[1:])):
 b=i-n
 sub=wanted.get(b,[l,h])
 assert sub[0]==l and sub[-1]==h
 cuts+=sub[:-1];parents+=[i]*(len(sub)-1)
cuts.append(cut[-1]);assert all(a<b for a,b in zip(cuts,cuts[1:]))
K=len(parents);head=' '.join([magic,side,ext,ll,str(K-1-n),types,ps,root])
Path(out+'.dat').write_text('\n'.join([head]+lines[1:a]+list(map(dy,cuts))+lines[a+B+1:])+'\n')
new=bytearray();within=[i*T for i in parents]
for g in range(G):
 start=g*B*T
 for i in within:new+=raw[start+i:start+i+T]
assert len(new)==G*K*T
Path(out+'-seed.bin').write_bytes(new)
watch=set();roots=[]
for r in m['root']:
 if not r or not r['bins']:continue
 g=r['geom'];i,j=divmod(g,S)
 P=tuple(map(F,r['ratio_interval']))
 z=[]
 for y,p in [(g,P),(j*S+i,(1/P[1],1/P[0]))]:
  for k,(l,h) in enumerate(zip(cuts,cuts[1:])):
   if l<=p[0]<=p[1]<=h:
    z.append([y,k-n,parents[k]-n])
    watch.update((y*K+k)*T+t for t in range(T))
 roots.append(z)
Path(out+'-study.json.watch').write_text('\n'.join(map(str,sorted(watch)))+'\n')
Path(out+'.json').write_text(json.dumps(dict(cuts=list(map(str,cuts)),parent_bins=[i-n for i in parents],
     roots=roots,width=n,states=S,types=T,seed=mask),indent=2)+'\n')
print('bins',B,'->',K,'slots',len(raw),'->',len(new),'initial live',sum(raw),'->',sum(new),'physical cells',roots)
