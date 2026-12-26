"""Bind a capture to exact inputs; no final assertion without audit+closure.
Run wrapper hashes before/after the experiment and writes the sidecar only
after a normal success or resource-capped return. Audit verifies all hashes
and refuses mismatched geometry/partition/axis mode or a modified capture.
"""
from pathlib import Path
import subprocess,os,sys,json,hashlib,struct,argparse
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  while b:=f.read(1024*1024):h.update(b)
 return h.hexdigest()
def rec(p):
 p=Path(p).resolve()
 return dict(path=str(p),sha256=sha(p))
def header(p):
 with open(p,'rb')as f:h=struct.unpack('<10I',f.read(40))
 assert h[0]==0x48535031
 return list(h)
def cfg(args):
 d={'chart':rec(args.chart),'geometry':rec(args.geometry),'base':rec(args.base),'axis_mode':args.axis}
 for name in ['support','partition']:
  v=getattr(args,name);d[name]=rec(v) if v else None
 return d
def env(d):
 e=os.environ.copy()
 for k in ('SHAPE_PARTITION','SHAPE_AXIS_MODE','WAVE_SHAPE_MASK','PRODUCT_TIER','PRODUCT_MIDPOINT','PRODUCT_SAMPLES','FINE_SHAPE_MASK'):e.pop(k,None)
 e['SHAPE_AXIS_MODE']=str(d['axis_mode']);e['HAZEL_GEOMETRY_MASK']=d['geometry']['path']
 if d['support']:e['WAVE_SHAPE_MASK']=d['support']['path']
 if d['partition']:e['SHAPE_PARTITION']=d['partition']['path']
 return e
def verify(d):
 for k in ('chart','geometry','base','support','partition','checkpoint','search_executable','audit_executable'):
  if k in d and d[k]:
   assert sha(d[k]['path'])==d[k]['sha256'],f'{k} changed'
a=argparse.ArgumentParser();sub=a.add_subparsers(dest='action',required=True)
r=sub.add_parser('run')
for k in ('chart','geometry','base','checkpoint','search'):r.add_argument('--'+k,required=True)
r.add_argument('--support');r.add_argument('--partition');r.add_argument('--axis',type=int,default=0);r.add_argument('--tier',action='store_true');r.add_argument('--midpoint',action='store_true');r.add_argument('--samples',type=int,choices=(1,9),default=1)
for k in ('G','S','depth','row','sx','sy','atom','pops','seconds'):r.add_argument('--'+k,type=int,required=True)
b=sub.add_parser('audit');b.add_argument('--binding',required=True);b.add_argument('--audit',required=True);b.add_argument('--empty',required=True);b.add_argument('--shard',type=int,default=0);b.add_argument('--shards',type=int,default=1)
args=a.parse_args()
if args.action=='run':
 d=cfg(args);d['search_executable']=rec(args.search);d['tier']=args.tier;d['midpoint']=args.midpoint;d['samples']=args.samples;p=Path(args.checkpoint).resolve();e=env(d)
 if args.tier:e['PRODUCT_TIER']='1'
 if args.midpoint:e['PRODUCT_MIDPOINT']='1';e['PRODUCT_SAMPLES']=str(args.samples)
 par=[getattr(args,k)for k in ('G','S','depth','row','sx','sy','atom','pops','seconds')]
 d['arguments']=par
 cmd=[d['search_executable']['path'],d['chart']['path'],d['base']['path'],*map(str,par),str(p)]
 code=subprocess.run(cmd,env=e).returncode
 assert code in (0,2),code
 verify(d);d['checkpoint']=rec(p);d['header']=header(p);d['returncode']=code
 assert d['header'][4:7]==par[:3] and d['header'][7]==args.row*args.G**2+args.sx*args.G+args.sy and d['header'][8]==args.atom
 Path(str(p)+'.binding.json').write_text(json.dumps(d,indent=2)+'\n')
 print('Bound exact capture',p.name,d['checkpoint']['sha256'],flush=True)
 sys.exit(code)
else:
 d=json.load(open(args.binding));verify(d)
 assert header(d['checkpoint']['path'])==d['header']
 e=env(d)
 # Blank base mask: audit must see only recorded donor runs.
 empty=Path(args.empty);assert empty.stat().st_size==2*d['header'][1]**2*d['header'][2] and not empty.read_bytes().strip()
 r=subprocess.run([str(Path(args.audit).resolve()),d['chart']['path'],str(empty.resolve()),d['checkpoint']['path'],str(args.shard),str(args.shards)],env=e)
 verify(d);sys.exit(r.returncode)
