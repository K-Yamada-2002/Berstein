#!/usr/bin/env python3
"""Equalize search across the physical window rather than a single DFS budget."""
from pathlib import Path
import argparse,concurrent.futures,json,subprocess,time
p=argparse.ArgumentParser()
p.add_argument("case");p.add_argument("lo");p.add_argument("hi")
p.add_argument("--shards",type=int,default=12);p.add_argument("--bins",type=int,default=2500)
p.add_argument("--budget",type=int,default=5000000);p.add_argument("--depth",type=int,default=40)
p.add_argument("--ban-depth",type=int,default=6);p.add_argument("--mode",default="cond")
p.add_argument("--threads",type=int,default=6);p.add_argument("--bias",default="width")
o=p.parse_args()
S=10**18
def pos(x):
 a,b=x.split('.');assert len(b)<=18
 return int(a)*S+int(b.ljust(18,'0'))
def dec(x):
 return f'{x//S}.{x%S:018}'
l,h=pos(o.lo),pos(o.hi)
cuts=[l+(h-l)*j//o.shards for j in range(o.shards+1)]
out=Path(o.case);out.mkdir(exist_ok=True)
def run(i):
 s=time.monotonic()
 args=["./cmsh",dec(cuts[i]),dec(cuts[i+1]),str(o.bins),str(o.budget),str(o.depth),str(o.ban_depth),o.mode,o.bias]
 v=json.loads(subprocess.check_output(args));end=time.monotonic()
 lo,hi,step=map(int,(v['loGrid'],v['hiGrid'],v['step']))
 assert lo==cuts[i] and hi==cuts[i+1]
 a=v['counts'];C=[]
 for k,x in enumerate(a):
  if x:continue
  q=(lo+k*step,min(lo+(k+1)*step,hi))
  if C and q[0]==C[-1][1]:C[-1]=(C[-1][0],q[1])
  else:C.append(q)
 r=dict(args=args,stats=v['stats'],zeros=a.count(0),gaps=[list(map(dec,z))for z in C],minimum=min(a),maximum=max(a),bins=len(a),duration=round(end-s,3),v=v)
 (out/f'shard-{i:03}.json').write_text(json.dumps(r))
 del r['v']
 print(json.dumps(dict(shard=i,**r)),flush=True)
 return len(C)
with concurrent.futures.ThreadPoolExecutor(o.threads) as q:
 print(json.dumps(dict(total_open_spans=sum(q.map(run,range(o.shards))))),flush=True)
