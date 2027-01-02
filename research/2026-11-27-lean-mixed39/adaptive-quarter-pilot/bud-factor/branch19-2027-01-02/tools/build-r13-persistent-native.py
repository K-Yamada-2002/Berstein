from pathlib import Path
import json,subprocess,hashlib
p=Path.cwd();core=p/'lean-core-restart';out=p/'r13-native';m='HazelAuxPersistentReplayR13'
f=p/'jan2-source'/(m+'.lean');c=out/(m+'.c');o=out/(m+'.o')
with (out/(m+'.log')).open('w')as h:
 subprocess.run(['lean','-c',str(c),f.name],cwd=f.parent,stdout=h,stderr=subprocess.STDOUT,check=True)
 subprocess.run(['leanc','-c','-O2','-DLEAN_EXPORTING','-fPIC',str(c),'-o',str(o)],stdout=h,stderr=subprocess.STDOUT,check=True)
dep=[core/x[1]for x in json.loads((core/'native-objs/objects.json').read_text())]
custom=[]
for f0 in sorted((core/'native-custom').glob('*.json')):
 d=json.loads(f0.read_text())
 if isinstance(d,dict) and d['module']!='HazelStreamReplay':custom.append(core/d['object'])
extra=[out/'HazelDonorWitness.o',p/'stage/native19/HazelLongDonor.o']+[out/(x+'.o')for x in ['HazelAuxGraphR13','HazelAuxDonorR13','HazelAuxCacheCoreR13','HazelAuxCachedR13',m]]
try:subprocess.run(['leanc','-O2','-o',str(out/'r13-persistent-native'),*map(str,dep+custom+extra)],check=True)
except subprocess.CalledProcessError as e:raise SystemExit(f'link return {e.returncode}')
(out/'persistent-receipt.json').write_text(json.dumps({'source_sha256':hashlib.file_digest(f.open('rb'),'sha256').hexdigest(),'object_sha256':hashlib.file_digest(o.open('rb'),'sha256').hexdigest(),'binary_sha256':hashlib.file_digest((out/'r13-persistent-native').open('rb'),'sha256').hexdigest()},indent=2)+'\n')
