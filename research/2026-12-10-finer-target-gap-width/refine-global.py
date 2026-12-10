"""Refine the existing uniform gap bound without assuming the unproved interval."""
from pathlib import Path
import argparse,concurrent.futures as C,hashlib,json,os,resource,subprocess,time
P=argparse.ArgumentParser();P.add_argument('output');P.add_argument('--local-range',type=int,nargs=2);P.add_argument('--width',type=int,default=5_000_000)
P.add_argument('--shard-bins',type=int,default=80_000);P.add_argument('--limit',type=int,default=0)
P.add_argument('--jobs',type=int,default=6);P.add_argument('--budget',type=int,default=3_600_000)
P.add_argument('--discard-audited',action='store_true');P.add_argument('--offset',type=int,default=0)
o=P.parse_args();root=Path(o.output);root.mkdir(exist_ok=True)
D=10**15; L=4100000000000000; H=4373473241262008
if o.local_range:L,H=o.local_range
q=o.width*o.shard_bins
def f(x):return f'{x//D}.{x%D:015}'
Z=[(lo,min(lo+q,H))for lo in range(L,H,q)]
def write(i,a,b):
 name=f'{i:04}'
 pin=root/f'{name}.json';receipt=pin.with_suffix('.tmp')
 A,B=f(a),f(b); n=(b-a+o.width-1)//o.width
 w=root/f'{name}.tsv'
 st=time.monotonic()
 args=['./net61',A,B,str(n),str(o.budget),'30']
 with w.open('wb')as z:
  r=subprocess.run(args,stdout=z,stderr=subprocess.PIPE,check=True)
 if w.stat().st_size<=0:raise RuntimeError('empty finder shard')
 s=r.stderr.decode().strip();cnt=int(s.rsplit('occupied=',1)[1].split('/')[0])
 sha=hashlib.sha256(w.read_bytes()).hexdigest()
 js=dict(i=i,start=A,end=B,bins=n,count=cnt,sha256=sha,cmd=args,discovery=s,seconds=round(time.monotonic()-st,3))
 if cnt==n:
  p=subprocess.check_output(['./audit61',str(w),A,B,str(n)],text=True)
  js['audit']=p.strip()
 else:
  hit={int(l.split()[0])for l in w.open()}
  assert len(hit)==cnt
  intervals=[]
  for j in range(n):
   if j in hit:continue
   if intervals and intervals[-1][-1]==j:intervals[-1][-1]+=1
   else:intervals.append([j,j+1])
  js['missing']=intervals
 js['total_seconds']=round(time.monotonic()-st,3);receipt.write_text(json.dumps(js)+'\n');receipt.replace(pin)
 if o.discard_audited and cnt==n:w.unlink()
 return js
X=list(enumerate(Z))[o.offset:]
if o.limit:X=X[:o.limit]
with C.ThreadPoolExecutor(o.jobs)as p:
 fs=[p.submit(write,i,a,b)for i,(a,b) in X]
 for ftr in C.as_completed(fs):
  print(json.dumps(ftr.result()),flush=True)
print(json.dumps(dict(aggregate_child_cpu=resource.getrusage(resource.RUSAGE_CHILDREN).ru_utime,aggregate_child_sys=resource.getrusage(resource.RUSAGE_CHILDREN).ru_stime,shards=len(X),total_expected=len(Z))),flush=True)
