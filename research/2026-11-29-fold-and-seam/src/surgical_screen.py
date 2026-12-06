from concurrent.futures import ThreadPoolExecutor
import subprocess,sys,json
from pathlib import Path
from collections import Counter
tool,meta,out=sys.argv[1:]
m=json.load(open(meta)); base=m['forbidden']
def f(xs):
 try:p=subprocess.run([sys.executable,tool,','.join(xs)],capture_output=True,text=True,timeout=18)
 except subprocess.TimeoutExpired:return None
 return json.loads(p.stdout) if not p.returncode else None
a=f(base);assert a
(l,lp),(r,rp)=a['win'];w=(l+lp*5)[::-1]+'3'+r+rp*5
gl=m['prototypes']
C={tuple(sorted({x,x[::-1]})) for k in range(7,12) for i in range(len(w)-k+1) if not any(b in (x:=w[i:i+k]) for b in base)}
def test(extra):
 b=f(base+list(extra))
 if b is None:return None
 return [extra,b['near'][0],len({x[:i] for x in b['bans'] for i in range(len(x))}),b]
with ThreadPoolExecutor(4) as pool:
 rows=sorted((r for r in pool.map(test,sorted(C)) if r),key=lambda r:(r[1],r[2],r[0]))
Path(out).write_text(json.dumps(dict(all=len(C),parsed=len(rows),old=a,rows=rows),indent=2)+'\n')
xs=[]
for r in rows:
 if (round(r[1],10),r[2]) in xs:continue
 xs.append((round(r[1],10),r[2]))
 print(r[:3])
