from pathlib import Path
import json,subprocess,hashlib
from concurrent.futures import ThreadPoolExecutor
p=Path.cwd(); core=p/'lean-core-restart';out=p/'r13-native'
mods=['HazelAuxGraphR13','HazelAuxDonorR13','HazelAuxRootReplayR13']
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
w=p/'repo/research/2026-11-27-lean-mixed39/adaptive-quarter-pilot/bud-factor/HazelDonorWitness.lean'
wc=out/'HazelDonorWitness.c';wo=out/'HazelDonorWitness.o'
subprocess.run(['lean','-c',str(wc),w.name],cwd=w.parent,check=True)
subprocess.run(['leanc','-c','-O2','-DLEAN_EXPORTING','-fPIC',str(wc),'-o',str(wo)],check=True)
extra=[wo,p/'stage/native19/HazelLongDonor.o']
subprocess.run(['leanc','-O2','-o',str(out/'r13-root-native'),*map(str,dep+custom+extra+[out/(m+'.o')for m in mods])],check=True)
(out/'receipt.json').write_text(json.dumps({'compiled':rec,'binary_sha256':hashlib.file_digest((out/'r13-root-native').open('rb'),'sha256').hexdigest()},indent=2)+'\n')
