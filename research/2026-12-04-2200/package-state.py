"""Select an exact resumable state and bind original input/masks and archive bytes."""
from pathlib import Path
import hashlib,subprocess,zipfile,json,sys,tempfile,struct
from datetime import datetime,timezone
case,src,state,target,tag=sys.argv[1:]
src=Path(src);state=Path(state);target=Path(target)
items={'scope.state':state}|{p:src/p for p in ('candidate.dat','candidate.json','seed.bin','demand.bin','preference.bin')}
def H(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
with state.open('rb')as f:
 m,N,T=struct.unpack('<QQQ',f.read(24));assert m==0x53434f5045303031
 f.seek(24+3*N);R=struct.unpack('<Q',f.read(8))[0];f.seek(R*8,1)
 visits=struct.unpack('<Q',f.read(8))[0]
 assert len(items['demand.bin'].read_bytes())==len(items['preference.bin'].read_bytes())==N
assert not target.exists()
with tempfile.TemporaryDirectory(dir=target.parent)as directory:
 tmp=Path(directory);r={}
 for n,p in items.items():
  z=tmp/(n+'.zst')
  subprocess.run(['zstd','-q','-8','-T2','-o',str(z),str(p.resolve())],check=True)
  r[n]={'raw_bytes':p.stat().st_size,'raw_sha256':H(p),'zst_bytes':z.stat().st_size,'zst_sha256':H(z)}
 info={'case':case,'kind':'search-only-checkpoint','strategy':tag,'utc':datetime.now(timezone.utc).isoformat(),'visits':visits,'members':r}
 with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_STORED)as f:
  for n in r:f.write(tmp/(n+'.zst'),n+'.zst')
  f.writestr('manifest.json',json.dumps(info,indent=2)+'\n')
 with zipfile.ZipFile(target)as f:
  assert f.testzip() is None
  assert json.loads(f.read('manifest.json'))==info
  for n,g in r.items():
   z=tmp/(n+'.zst')
   zz=hashlib.sha256()
   with f.open(n+'.zst')as q:
    assert f.getinfo(n+'.zst').file_size==g['zst_bytes']
    for b in iter(lambda:q.read(512*1024),b''):zz.update(b)
   assert zz.hexdigest()==g['zst_sha256']
   with subprocess.Popen(['zstd','-dc',str(z)],stdout=subprocess.PIPE)as proc:
    hs=hashlib.sha256();size=0
    for b in iter(lambda:proc.stdout.read(1024*1024),b''):hs.update(b);size+=len(b)
    assert proc.wait()==0 and hs.hexdigest()==g['raw_sha256'] and size==g['raw_bytes']
print(json.dumps(dict(name=target.name,size=target.stat().st_size,sha256=H(target),verified=True,manifest=info),indent=2))
