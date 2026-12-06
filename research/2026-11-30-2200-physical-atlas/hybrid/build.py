"""Selective memory-three chart aliases, with integer shape containment checks."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import json,sys
def read(stem):
 m=json.loads(Path(stem+'.json').read_text());a=Path(stem+'.dat').read_text().splitlines()
 h=list(map(int,a[0].split()[1:])); S,E,L,H,T,P,root=h
 b=a[1:1+T]; pp=[tuple(map(int,q.split()))for q in a[1+T:1+T+P]]
 k=1+T+P;grid=a[k:k+H-L+2];k+=H-L+2
 state=[]
 for i in range(S):
  _,_,_,_,n=map(int,a[k+1].split())
  fixed=a[k:k+2+n];k+=2+n
  r=[tuple(map(int,u.split()))for u in a[k:k+E]];k+=E
  state.append((fixed,r))
 assert k==len(a)
 return m,h,b,pp,grid,state
u,v,dst,enabled,chosen=sys.argv[1:]
M,h,bs,P,G,C=read(u); N,h1,z,Q,Fine,S=read(v)
assert G==Fine and bs==z and M['forbidden']==N['forbidden']
D=2**48;n=len(C);keys=list(map(tuple,M['geometry'])); ks=list(map(tuple,N['geometry']))
idx={k:i for i,k in enumerate(keys)}
mapping=[idx[c,p,s[-2:]]for c,p,s in ks]
E=M['ext'];I={w:i for i,w in enumerate(N['ext'])}
assert set(E)==set(I)
assert {(E[a],E[b],c)for a,b,c in P}=={(N['ext'][a],N['ext'][b],c)for a,b,c in Q}
want={int(i)for i in chosen.split(',')};fine=[i for i,k in enumerate(mapping)if k in want]; Hf={i:n+j for j,i in enumerate(fine)}
alias=[(w,1) for w in E if 1<=len(w)<=2]
labels=[(w,0)for w in E]+alias
jump={E.index(w):len(E)+j for j,(w,x) in enumerate(alias)}
P1=set(P)
for a,b,flag in P:
 if flag or len(E[a])+len(E[b])>5:continue
 if a in jump:P1.add((jump[a],b,flag))
 if b in jump:P1.add((a,jump[b],flag))
 if a in jump and b in jump:P1.add((jump[a],jump[b],flag))
P1=sorted(P1);fine_ix={k:i for i,k in enumerate(ks)}
def box(state):
 _,a,b,_,_=map(int,state[0][1].split());return F(a,D),F(b,D)
def periodic_boxes(st):
 z=st[1][0]
 return tuple(st[0][2+j] for j in z[-2:])
assert all(periodic_boxes(S[j])==periodic_boxes(C[i])for j,i in enumerate(mapping))
def image(w,R):
 a,b=R
 for d in w:a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
def lift(isfine,s,w,flag,source,z0):
 if z0[0]<0:return (-1,)
 j=z0[0]
 if not w:return ((Hf[s] if isfine else s),*z0[1:])
 coarse=mapping[j] if isfine else j
 target=coarse
 if flag:
  if enabled=='0':return (-1,)
  source_word=(N if isfine else M)['prototypes'][s]
  k=keys[coarse]; key=(k[0],k[1],(source_word+w)[-3:])
  c=fine_ix[key]
  if isfine:assert c==j
  if c not in Hf:return (-1,)
  low,high=image(w,box(source));lo,hi=box(S[c])
  if not lo<=low<=high<=hi:return (-1,)
  target=Hf[c]
 return (target,*z0[1:])
audit=[];states=[];count=0
for isfine,s in [(False,i)for i in range(n)]+[(True,i)for i in fine]:
 source=(S if isfine else C)[s]
 states.extend(source[0]); flags=[]
 for w,b in labels:
  raw=source[1][I[w] if isfine else E.index(w)]
  t=lift(isfine,s,w,b,source,raw)
  if b and t[0]>=0:count+=1
  states.append(' '.join(map(str,t)));flags.append(t[0])
 audit.append(flags)
h[0]=n+len(fine);h[1]=len(labels);h[5]=len(P1)
Path(dst+'.dat').write_text('\n'.join(['FREIMAN_DYADIC_GRAPH_V1 '+' '.join(map(str,h)),*bs,*(' '.join(map(str,t))for t in P1),*G,*states])+'\n')
Path(dst+'.json').write_text(json.dumps(dict(geometry=M['geometry']+[N['geometry'][i]for i in fine],pitch=M['pitch'],forbidden=M['forbidden'],ext=labels,coarse_count=n,fine_source=fine,projection=list(range(n))+[mapping[i]for i in fine],targets=audit),indent=2)+'\n')
print(json.dumps(dict(side_states=h[0],pair_choices=h[5],fine_states=len(fine),refinement_move_count=count,partial_only=True)))
