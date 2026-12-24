"""Add state18's formerly dangerous digit3 to the prior N57 bridge,
using Y13's more permissive safe cap and two short 32/33 return words."""
from pathlib import Path
import json,sys,os
p=Path('out');repo=Path(os.environ['BERSTEIN_REPO'])/'research'
sys.path.insert(0,str(repo/'2026-12-20-width'));from chart import Chart
old=json.load(open(repo/'2026-12-20-width/hazel.json'));a=Chart(tuple(old['bans']),old['width'],old['grid'],old['scale'],split=tuple(old['split']),group=old['group'])
mp=json.load(open(p/'state-map.json'));M=mp['states'];v=list(map(int,(p/'chart').read_text().split()));N,W,D,T,Q=v[:5];assert N==57;rows=[v[5+9*i:5+9*(i+1)]for i in range(N)]
cut=v[5+9*N:5+9*N+W*T+1];partial=v[-N:];geo=(p/'geometry.mask').read_text().split()[1:]
assert rows[18][2]==-1 and partial[18]==-1;rows[18][2]=57
def image(lo,hi,d):return Q*Q//(d*Q+hi),-(-Q*Q//(d*Q+lo))
j=a.edges[M[18][1]][2];assert j>=0
lo,hi=image(rows[18][3],rows[18][4],3);ee=[-1,37,33]
for d,t in ((2,37),(3,33)):
 assert a.edges[j][d-1]==M[t][1];x,y=image(lo,hi,d);assert rows[t][3]<=x<y<=rows[t][4]
rows.append(ee+[lo,hi]+list(a.ends[j]));geo.append(''.join('1'if t>=0 else '0'for t in a.edges[j]));partial.append(-1);M.append([-1,j])
NN=len(rows)
for i,row in enumerate(rows):
 for d,t in enumerate(row[:3],1):
  if t<0:continue
  assert a.edges[M[i][1]][d-1]==M[t][1]
  x,y=image(row[3],row[4],d);assert rows[t][3]<=x<=y<=rows[t][4]
def has(w):
 S=set(range(NN))
 for d in map(lambda x:int(x)-1,w):S={rows[i][d]for i in S if rows[i][d]>=0}
 return bool(S)
Y=json.load(open(os.environ['Y_CONFIG']))['bans']
assert all(not has(w)for w in Y),[w for w in Y if has(w)]
assert has('13121123') and has('32112131')
out=Path('outY');out.mkdir(exist_ok=True)
with (out/'chart').open('w')as f:
 print(NN,W,D,T,Q,file=f)
 for r in rows:print(*r,file=f)
 print(*cut,file=f);print(*partial,file=f)
(out/'geometry.mask').write_text(str(NN)+'\n'+'\n'.join(geo)+'\n')
mp['states']=M;(out/'state-map.json').write_text(json.dumps(mp,indent=2))
r=json.load(open(p/'root-bindings.json'))[0]['row'];g,k=divmod(r,W);i,j=divmod(g//2,N);rr=(2*(i*NN+j)+g%2)*W+k
(out/'root-bindings.json').write_text(json.dumps([dict(pair=['111111','1231'],row=rr)],indent=2))
print(json.dumps(dict(old_states=N,new_states=NN,new_node=dict(state=57,word='3',geometry=M[-1][1],shape=[lo,hi],edges=ee),old_root=r,new_root=rr,old_root_states=[i,j],Y_bans_absent=True,strict_witness='13121123')))
