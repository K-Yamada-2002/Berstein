from pathlib import Path
from fractions import Fraction as F
import json,sys,subprocess
T0,T1=map(F,('4.3735085002','4.3735085033'))
B='1313,21312,311131213,312131113,3131,131212131,3121213'
R=[]
for p in sorted(Path('below-w13/alternative-root').glob('slit-11-*.json')):
 R.extend((F(l),F(r),a,b,*z) for l,r,a,b,*z in json.loads(p.read_text())if F(l)<T1 and F(r)>T0)
C={}
for l,r,a,b,*z in R:
 w=min(r,T1)-max(l,T0);k=(a,b)
 if k not in C or C[k]<w:C[k]=w
roots=sorted(C,key=lambda k:(-C[k],len(k[0])+len(k[1]),k))
print('entries',len(R),'different prefixes',len(roots),flush=True)
G={}
for i in range(0,min(len(roots),320),24):
 group=roots[i:i+24]
 p=subprocess.run([sys.executable,'research/2026-12-01-evening-numerical/source/guard-fast.py',B,*['/'.join(k)for k in group]],capture_output=True,text=True)
 for line in p.stdout.splitlines():
  o=json.loads(line);G[tuple(o['root'])]=F(o['upper'])
 if p.returncode:
  for k in group:
   if k in G:continue
   p=subprocess.run([sys.executable,'research/2026-12-01-evening-numerical/source/guard-fast.py',B,'/'.join(k)],capture_output=True,text=True)
   if not p.returncode:
    o=json.loads(p.stdout);G[k]=F(o['upper'])
 eligible=[(max(l,G[a,b]),r,a,b,*z)for l,r,a,b,*z in R if (a,b)in G and max(l,G[a,b])<r and max(l,G[a,b])<T1 and r>T0]
 if eligible:
  print('guarded rows',len(eligible),'best rough cap',float(min(G.values())),flush=True)
  for row in eligible:
   if row[0]<T0<T1<row[1]:
    o=[str(T0),str(T1),*row[2:]]
    p=Path('below-w13/alternative-root/result-slit.json');p.write_text(json.dumps(dict(guard_floor=str(T0),upper=str(T1),chain=[o]),indent=2)+'\n')
    print('single complete bridge',o,flush=True)
    raise SystemExit(0)
print('checked',len(G),'best cap',float(min(G.values(),default=F(9))),flush=True)
Path('below-w13/alternative-root/slit-guard-results.json').write_text(json.dumps(dict(guards=[['/'.join(k),str(v)]for k,v in G.items()],accepted=len(eligible),root_count=len(roots)),indent=2)+'\n')
