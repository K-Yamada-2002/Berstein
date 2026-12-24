"""Preserve every old P product state, shape, old envelope coordinate and
edge. Add three short synchronized X-safe excursions after source35's
previously forbidden digit 1. Verify all X banned words absent from the
entire augmented labeled graph, including overlapping excursions."""
from pathlib import Path
import sys,json,os
from fractions import Fraction as F
p=Path(os.environ['P_BASE']);repo=Path(os.environ['BERSTEIN_REPO'])/'research'
sys.path.insert(0,str(repo/'2026-12-20-width'));from chart import Chart,UNIT
old=json.loads((repo/'2026-12-20-width/hazel.json').read_text())
a=Chart(tuple(old['bans']),old['width'],old['grid'],old['scale'],split=tuple(old['split']),group=old['group'])
mp=json.load(open(p/'state-map.json'));M=mp['states'];v=list(map(int,(p/'chart').read_text().split()));N,W,D,T,Q=v[:5];rows=[v[5+9*i:5+9*(i+1)]for i in range(N)]
cut=v[5+9*N:5+9*N+W*T+1];partial=v[-N:];geo=(p/'geometry.mask').read_text().split()[1:];assert N==53 and len(M)==N
assert rows[35][0]==-1 and partial[35]==-1
rows[35][0]=53;paths={'1':53,'11':54,'112':55,'113':56}
returns={'1122':20,'1132':37,'1133':33};newstates=[]
def image(lo,hi,d):
 flo=Q*Q//(int(d)*Q+hi);fhi=-(-Q*Q//(int(d)*Q+lo));return flo,fhi
for word,i in paths.items():
 parent=35 if len(word)==1 else paths[word[:-1]];j=M[parent][1]
 d=int(word[-1]);jj=a.edges[j][d-1];assert jj>=0
 lo,hi=image(rows[parent][3],rows[parent][4],d)
 ee=[-1]*3
 for t in range(1,4):
  w=word+str(t)
  if w in paths:ee[t-1]=paths[w]
  elif w in returns:
   z=returns[w];ee[t-1]=z
   assert a.edges[jj][t-1]==M[z][1]
   x,y=image(lo,hi,t);assert rows[z][3]<=x<y<=rows[z][4],(z,x,y,rows[z][3:5])
 assert max(ee)>=0
 rows.append(ee+[lo,hi]+list(a.ends[jj]));geo.append(''.join('1'if t>=0 else '0'for t in a.edges[jj]));partial.append(-1);M.append([-1,jj])
 newstates.append(dict(state=i,word=word,geometry=jj,shape=[lo,hi],edges=ee))
NN=len(rows)
# Exact shape inclusions, old geometry simulation and partial validity.
for i,row in enumerate(rows):
 for d,t in enumerate(row[:3],1):
  if t<0:continue
  assert a.edges[M[i][1]][d-1]==M[t][1]
  x,y=image(row[3],row[4],d);assert rows[t][3]<=x<=y<=rows[t][4],(i,d,t)
 if partial[i]>=0:
  t=partial[i];assert rows[t][3]<=row[3]<row[4]<=rows[t][4]
  assert M[t][1]==a.partial[M[i][1]]
def has(w):
 S=set(range(NN))
 for d in map(lambda x:int(x)-1,w):S={rows[i][d]for i in S if rows[i][d]>=0}
 return bool(S)
X=json.load(open(os.environ['X_CONFIG']))['bans']
assert all(not has(w)for w in X),[w for w in X if has(w)]
assert has('32112131') # strict extension of P
out=Path('out');out.mkdir(exist_ok=True)
with (out/'chart').open('w')as f:
 print(NN,W,D,T,Q,file=f)
 for r in rows:print(*r,file=f)
 print(*cut,file=f);print(*partial,file=f)
(out/'geometry.mask').write_text(str(NN)+'\n'+'\n'.join(geo)+'\n')
mp['states']=M;mp['ordinary_original']=mp['ordinary'];mp['ordinary']=mp['ordinary'] # new ordinary states appended after old partials (shape auditor doesn't require order)
(out/'state-map.json').write_text(json.dumps(mp,indent=2))
# Preserve the old physical root's exact old states and ratio bin, changing
# only row ID due to N.
r=73299;g,k=divmod(r,W);i,j=divmod(g//2,N);rr=(2*(i*NN+j)+g%2)*W+k
(out/'root-bindings.json').write_text(json.dumps([dict(pair=['111111','1231'],row=rr)],indent=2))
print(json.dumps(dict(old_states=N,new_states=NN,new_nodes=newstates,old_root=r,new_root=rr,old_root_states=[i,j],X_bans_absent=True,strict_witness='32112131')))
