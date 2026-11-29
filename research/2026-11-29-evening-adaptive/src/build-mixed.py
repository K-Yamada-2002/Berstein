"""Direct product of two different certified chart generators, discovery only."""
from pathlib import Path
import hashlib,json,sys
A,B,dst=sys.argv[1:]
def get(n):
 p=Path(n+'.dat').read_text().splitlines();m=json.loads(Path(n+'.json').read_text())
 magic,S,E,L,H,T,K,r=p[0].split();S,E,L,H,T,K,r=map(int,(S,E,L,H,T,K,r))
 assert magic=='FREIMAN_DYADIC_GRAPH_V1' and E==len(m['ext']) and S==len(m['geometry'])
 q=1+T+K
 bands,pairs,grid=p[1:1+T],p[1+T:q],p[q:q+H-L+2]
 q+=H-L+2
 sides=[]
 for i in range(S):
  n=int(p[q+1].split()[-1]);z=q+2+n
  sides.append((p[q:z],p[z:z+E]));q=z+E
 assert q==len(p)
 return m,L,H,bands,pairs,grid,sides
a,l,h,T,pa,I,sa=get(A);b,m,n,U,pb,J,sb=get(B)
assert (l,h,T,I)==(m,n,U,J)
E=list(dict.fromkeys(a['ext']+b['ext']));e={x:i for i,x in enumerate(E)}
assert E[0]==""
P=set()
for old,table in ((a,pa),(b,pb)):
 for z in table:
  x,y,k=map(int,z.split());P.add((e[old['ext'][x]],e[old['ext'][y]],k))
assert all(u or v for u,v,_ in P)
SA=len(sa);SB=len(sb);S=SA+SB
out=[f'FREIMAN_DYADIC_GRAPH_V1 {S} {len(E)} {l} {h} {len(T)} {len(P)} 0',*T,*(' '.join(map(str,z))for z in sorted(P)),*I]
for offset,meta,src in ((0,a,sa),(SA,b,sb)):
 for side,rows in src:
  out+=side
  X=['-1']*len(E)
  for w,txt in zip(meta['ext'],rows):
   z=txt.split();i=int(z[0])
   if i>=0:
    assert 0<=i<len(src) and len(z)==11
    z[0]=str(i+offset)
    z[2]='0' # Never assume derivative equality across different languages.
    X[e[w]]=' '.join(z)
   else:assert z==['-1']
  out+=X
Path(dst+'.dat').write_text('\n'.join(out)+'\n')
D=dict(a);D.update(ext=E,geometry=a['geometry']+b['geometry'],prototypes=a['prototypes']+b['prototypes'],root=[],languages=[a['forbidden'],b['forbidden']],state_block=[0,SA,S],parents=[hashlib.sha256(Path(x+'.dat').read_bytes()).hexdigest() for x in (A,B)])
Path(dst+'.json').write_text(json.dumps(D,indent=2)+'\n')
C=(h-l+1)*len(T); raw=bytearray(S*S*C)
for x in range(SA):raw[(x*S+SA)*C:(x*S+S)*C]=b'\1'*(SB*C)
Path(dst+'.seed.bin').write_bytes(raw)
print('mixed states',SA,SB,'ext',len(E),'pairs',len(P),'possible atoms',sum(raw),'total slots',len(raw))
