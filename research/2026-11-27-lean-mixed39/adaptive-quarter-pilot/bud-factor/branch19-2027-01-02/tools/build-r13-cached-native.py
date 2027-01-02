from pathlib import Path
import json,subprocess,hashlib
from concurrent.futures import ThreadPoolExecutor
p=Path.cwd();core=p/'lean-core-restart';out=p/'r13-native'
mods=['HazelAuxCacheCoreR13','HazelAuxCachedR13','HazelAuxBatchReplayR13']
def build(m):
 f=p/'jan2-source'/(m+'.lean');c=out/(m+'.c');o=out/(m+'.o')
 with (out/(m+'.log')).open('w')as h:
  subprocess.run(['lean','-c',str(c),f.name],cwd=f.parent,stdout=h,stderr=subprocess.STDOUT,check=True)
  subprocess.run(['leanc','-c','-O2','-DLEAN_EXPORTING','-fPIC',str(c),'-o',str(o)],stdout=h,stderr=subprocess.STDOUT,check=True)
 print(m,flush=True)
 return {'module':m,'source_sha256':hashlib.file_digest(f.open('rb'),'sha256').hexdigest(),'object_sha256':hashlib.file_digest(o.open('rb'),'sha256').hexdigest()}
with ThreadPoolExecutor(max_workers=2)as ex: rec=list(ex.map(build,mods))
dep=[core/x[1]for x in json.loads((core/'native-objs/objects.json').read_text())]
custom=[]
for f in sorted((core/'native-custom').glob('*.json')):
 d=json.loads(f.read_text())
 if isinstance(d,dict) and d['module']!='HazelStreamReplay':custom.append(core/d['object'])
extra=[out/'HazelDonorWitness.o',p/'stage/native19/HazelLongDonor.o',out/'HazelAuxGraphR13.o',out/'HazelAuxDonorR13.o']
try:subprocess.run(['leanc','-O2','-o',str(out/'r13-cached-native'),*map(str,dep+custom+extra+[out/(m+'.o')for m in mods])],check=True)
except subprocess.CalledProcessError as e:raise SystemExit(f'link return {e.returncode}')
(out/'cached-receipt.json').write_text(json.dumps({'compiled':rec,'binary_sha256':hashlib.file_digest((out/'r13-cached-native').open('rb'),'sha256').hexdigest()},indent=2)+'\n')
