"""Scan the actual fixed marked root. Negative results are model-relative."""
from concurrent.futures import ThreadPoolExecutor
from random import Random
import json,subprocess
B='1313,3131,21312,311131213,312131113,131212131,2121311131212'
root=['111321','121331']
L=4373637185009;H=4373676789000
def run(a,b,d,cap):
 p=subprocess.run(['nice','-n','10','./screen',B,B,*root,str(a),str(b),'1000000000000',str(d),str(cap)],text=True,capture_output=True)
 if not p.stdout:raise RuntimeError(p.stderr)
 return json.loads(p.stdout)
def job(w):
 i,a,b,d,c=w;ans=run(a,b,d,c)
 return (i,a,b,d,ans)
tests=[(i,L,H,d,2900000)for i,d in enumerate((22,24,26,28,30))]
tests += [(10,4373676760000,4373676795000,34,2500000),
          (11,4373637185009,4373637210000,34,2500000)]
rng=Random(452)
sample=[]
for i in range(420):
 # Probe narrow bands throughout the eight-decimal left extension.
 u=L+int((H-L)*(i+rng.random())/420)
 sample.append((30+i,max(L,u-12006),min(H,u+12006),32,400000))
out=[]
with ThreadPoolExecutor(2) as E:
 for item in E.map(job,tests+sample):
  i,a,b,d,x=item;out.append(x)
  if i<30 or x.get('gaps',0):print(json.dumps({'task':i,'bounds':[a,b],'depth':d,**x}),flush=True)
print(json.dumps({'trials':len(out),'capped':sum(bool(x.get('capped'))for x in out),'confirmed_negative_subslits':sum(x.get('gaps',0)for x in out)}),flush=True)
