from pathlib import Path as P
import importlib.util,sys,subprocess
spec=importlib.util.spec_from_file_location('graft',P('graft-rank6-31.py'))
g=importlib.util.module_from_spec(spec);sys.modules['graft']=g;spec.loader.exec_module(g)
rid=1118416;S=int(sys.argv[1]);F=int(sys.argv[2]);mode=sys.argv[3]
fs=[p for p in P('r5safe').glob('*.repair.ids')if str(rid) in p.read_text().splitlines()];assert len(fs)==1
f=P(fs[0].name.removesuffix('.repair.ids')+'.trace.zst');found=False;ls=[]
with subprocess.Popen(['zstd','-dc',str(f)],stdout=subprocess.PIPE,text=True)as proc:
 for l in proc.stdout:
  if l.startswith('R '):found=int(l.split()[1])==rid
  elif found:ls.append(l.strip())
 assert proc.wait()==0
node,end=g.parse(ls);assert end==len(ls)
base=P(f'graft-rank5-last2-S{S}-F{F}')
resolved={}
if mode=='finish':
 for l in P(str(base)+'.local.trace').read_text().splitlines():
  if l.startswith('G '):key=int(l.split()[1]);resolved[key]=[]
  else:resolved[key].append(l)
req=[];stats={'dropped':0,'grafts':0};tree=g.render(rid,node,node.need,S//16,F,req,resolved,stats)
P(str(base)+'.requests').write_text(''.join(' '.join(map(str,r))+'\n'for r in req))
print(stats,len(resolved),'/',len(req))
if mode=='finish' and not any(l.startswith('UNRESOLVED ')for l in tree):
 P(str(base)+'.trace').write_text(f'R {rid}\n'+'\n'.join(tree)+'\n')
 P(str(base)+'.success.ids').write_text(f'{rid}\n')
 print('full graft generated')
