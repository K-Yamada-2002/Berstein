from pathlib import Path
import json
Y=1<<46;S=10**13;ceil=lambda a,b:-(-a//b)
for p in sorted(Path('combined').glob('*.json')):
 known={tuple(map(tuple,g)) for g,*_ in json.loads((Path('half-certs')/p.name).read_text())}
 known|={tuple(map(tuple,g)) for g,*_ in json.loads((Path('block-half-certs')/p.name).read_text())}
 d=json.loads(p.read_text())
 records=[];H=[0,0,0,0];un=0
 for z in d['certified']:
  E=z['graph']
  if tuple(map(tuple,E))in known:continue
  G={i:[]for i,_,_ in E}
  for i,a,j in E:G[i].append((a,j))
  B={i:(Y//4,ceil(4*Y,5))for i in G}
  for _ in range(12):
   B={i:(min(Y*Y//(a*Y+B[j][1])for a,j in e),max(ceil(Y*Y,a*Y+B[j][0])for a,j in e))for i,e in G.items()}
  M={i:[(i,0,1)]for i in G}
  def trial(A):
   v={i:S for i in G}
   for k in range(1,14):
    v={i:sum(w*v[j]for j,w in e.items())//S for i,e in A.items()}
    if min(v.values())>S:return k
  for k in range(1,5):
   M={i:[(j,g,c+a*g)for q,c,g in e for a,j in G[q]]for i,e in M.items()}
   A={i:{}for i in G}
   for i,e in M.items():
    for j,c,b in e:A[i][j]=A[i].get(j,0)+(S*Y)//(c*B[j][1]+b*Y)
   n=trial(A)
   if n:H[k-1]+=1;records.append([E,k,n]);break
  else:un+=1
 (Path('lower-half-certs')/p.name).write_text(json.dumps(records,separators=(',',':'))+'\n')
 print(json.dumps(dict(file=p.name,additional=sum(H),one=H[0],two=H[1],three=H[2],four=H[3],unresolved=un)),flush=True)
