from pathlib import Path
import numpy as np,json,sys,subprocess,itertools
base=Path('switched.dat').read_text().splitlines(); h=base[0].split()
S,E,L,H,T,P=map(int,h[1:7]);g,k,t=217,-160,26;u,v=divmod(g,S)
def wher(S,E,L,H,T,P):
 q=1+T+P+(H-L+2);a=[]
 for s in range(S):
  nt=int(base[q+1].split()[-1]);z=q+2+nt
  a.append(z);q=z+E
 assert q==len(base);return a
pos=wher(S,E,L,H,T,P)
m=json.loads(Path('switched.json').read_text())
options=[(s,j,pos[s]+j) for s in (u,v) for j,(a,b) in enumerate(m['ext']) if b and base[pos[s]+j]!='-1']
x=np.zeros((S,S,H-L+1,T),dtype=np.uint8);x[u,v,k-L,t]=1;x.tofile('single-t26.bin')
res=[]
for count in range(len(options)+1):
 for kept in itertools.combinations(options,count):
  off={w for _,_,w in kept}
  p=base[:]
  for a,b,c in options:
   if c not in off:p[c]='-1'
  Path('one-trial.dat').write_text('\n'.join(p)+'\n')
  r=subprocess.run(['../audit','one-trial.dat','cloned.bin',str(g),str(g+1),'single-t26.bin'],capture_output=True,text=True)
  assert r.returncode in (0,1)
  keys=[(m['geometry'][s],m['ext'][j],m['geometry'][int(base[off].split()[0])]) for s,j,off in kept]
  res.append(dict(passes=r.returncode==0,edges=keys,stats=json.loads(r.stdout.splitlines()[-1])))
 for v in res:
  if v['passes']: print(json.dumps(v),flush=True)
 if any(v['passes'] for v in res):break
Path('minimal-switch-results.json').write_text(json.dumps(res,indent=2)+'\n')
