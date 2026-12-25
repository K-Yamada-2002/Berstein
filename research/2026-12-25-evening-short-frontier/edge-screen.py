"""Exploratory float screen of all one/two ordinary-edge cuts.
Never use these floats as certificate. Later regenerate strict candidates
via exact digit-language chart and rational height guard.
"""
import itertools,json
from pathlib import Path
import sys
p=Path('../../guard22/research/2026-12-20-width').resolve();sys.path.insert(0,str(p))
from chart import Chart,digits
cfg=json.load(open(p/'hazel.json'))
c=Chart(tuple(cfg['bans']),cfg['width'],cfg['grid'],cfg['scale'],split=tuple(cfg['split']),memory=cfg.get('memory',2),group='23')
adj=c.edges[:len(c.reps)];n=len(adj);l,r=[c.index[c.key(digits(w))]for w in cfg['roots'][0]]
edges=[(i,d,j)for i,row in enumerate(adj)for d,j in enumerate(row,1)if j>=0]
def prepend(w,a,b):
 for d in reversed(w):a,b=1/(int(d)+b),1/(int(d)+a)
 return a,b
def maxes(removed):
 keep=[e for z,e in enumerate(edges)if z not in removed]
 R=[(0.,1.)]*n
 for _ in range(40):
  V=[(1.,0.)]*n
  for i,d,j in keep:
   a,b=R[j]
   if a>b:continue
   x,y=V[i];V[i]=(min(x,1/(d+b)),max(y,1/(d+a)))
  R=V
 if R[l][0]>R[l][1]or R[r][0]>R[r][1]:return None
 L=[(0.,1.)]*n
 seeds=[(l,prepend('11111131231',*R[r])),(r,prepend('13213111111',*R[l]))]
 for _ in range(40):
  V=[(1.,0.)]*n
  for i,d,j in keep:
   a,b=L[i]
   if a>b:continue
   x,y=V[j];V[j]=(min(x,1/(d+b)),max(y,1/(d+a)))
  for i,(a,b)in seeds:
   x,y=V[i];V[i]=(min(x,a),max(y,b))
  L=V
 cap=max([3+L[i][1]+R[j][1]for i,d,j in keep if d==3 and L[i][0]<=L[i][1] and R[j][0]<=R[j][1]]+[3+prepend('213111111',*R[l])[1]+prepend('1',*R[r])[1]])
 a,b=prepend('111111',*R[l]);x,y=prepend('1231',*R[r])
 return dict(cap=cap,hull=[3+a+x,3+b+y],slack=3+b+y-max(cap,3+a+x),cut=[edges[i] for i in removed])
res=[]
for ncut in (1,2):
 for cut in itertools.combinations(range(len(edges)),ncut):
  m=maxes(set(cut))
  if m is not None:res.append(m)
 print('finished',ncut,flush=True)
# rank target spans below the current Astra candidate (and not too narrow)
for x in res:x['new_window']=max(0.,min(x['hull'][1],4.311801590503168)-max(x['cap'],x['hull'][0]))
res.sort(key=lambda x:(-x['new_window'],len(x['cut']),x['cap']))
json.dump(res,open('edge-screen.json','w'),indent=2)
for x in res[:30]:print(x,flush=True)
