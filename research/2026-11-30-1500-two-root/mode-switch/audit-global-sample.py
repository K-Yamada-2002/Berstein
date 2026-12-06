from pathlib import Path
import numpy as np,json,hashlib,random,re,subprocess
fixed,sw=[np.fromfile(x,dtype=np.uint8).reshape(1024,381*32) for x in ('fixed-global.json.alive.bin','mod-focus.bin')]
assert int(fixed.sum())==7302280 and int(sw.sum())==7356260
base=(sw==1)&(fixed==0)
r=random.Random(773631)
groups=[g for g in range(1024) if np.any(base[g])]
sel=np.zeros_like(sw)
p=[]
for g in r.sample(groups,min(96,len(groups))):
 k=int(r.choice(np.flatnonzero(base[g]).tolist()))
 sel[g,k]=1;p.append([g,k//32-190,k%32])
sel.tofile('global-difference-sample.bin')
q=[]
for mode in ('fixed','switched'):
 e=subprocess.run(['../audit',mode+'.dat','cloned.bin','0','1024','global-difference-sample.bin'],capture_output=True,text=True)
 assert e.returncode in (0,1)
 Path(mode+'-global-sample.log').write_text(e.stdout+e.stderr)
 pat=r'uncovered adopted row\(s\): geometry=(\d+) bin=(-?\d+) types=(.*?) vertices'
 fail=set((int(g),int(k),int(t))for g,k,ts in re.findall(pat,e.stderr) for t in ts.strip(',').split(',')if t)
 q.append(fail)
assert q[0] <= set(map(tuple,p)) and q[1] <= set(map(tuple,p))
print(json.dumps(dict(sample=len(p),source_geometry_count=len(groups),exact_rescues=len(q[0]-q[1]),
 two_pass=len(p)-len(q[0]|q[1]),both_fail=len(q[0]&q[1]),switch_only_fail=len(q[1]-q[0]),
 sampled=p,exact_failure_fixed=sorted(q[0]),exact_failure_switched=sorted(q[1]))))
