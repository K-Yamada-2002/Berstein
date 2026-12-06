"""Create a single compressed resumable artifact; verify every archive member."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile,ZIP_STORED
import json,subprocess,sys,tempfile
base=Path(sys.argv[1]).resolve();output=Path(sys.argv[2]).resolve();state=Path(sys.argv[3]).resolve()
n=sys.argv[4];kind=sys.argv[5];scope=Path(sys.argv[6]);mask=Path(sys.argv[7]);root=Path(sys.argv[8])
assert scope.is_dir() and all(x.is_file()for x in (state,scope/'candidate.dat',scope/'candidate.json',mask,root)) and output.suffix=='.zip' and not output.exists()
def digest(p):
 h=sha256()
 with p.open('rb')as f:
  for b in iter(lambda:f.read(1<<20),b''):h.update(b)
 return h.hexdigest()
def stream_digest(f):
 h=sha256()
 for b in iter(lambda:f.read(1<<20),b''):h.update(b)
 return h.hexdigest()
p=output.with_suffix('.tmp')
with tempfile.TemporaryDirectory(dir=base)as d, ZipFile(p,'x',compression=ZIP_STORED,allowZip64=True)as z:
 h=dict(case=n,kind=kind,utc=subprocess.check_output(['date','-u','+%FT%TZ'],text=True).strip(),members={})
 ingest=[
 ('scope.state',state),('candidate.dat',scope/'candidate.dat'),('candidate.json',scope/'candidate.json'),
 ('seed.bin',mask),('demand.bin',root),('preference.bin',scope/'pref.bin')]
 for name,src in ingest:
  src=src.resolve()
  target=Path(d)/(name+'.zst')
  subprocess.run(['zstd','-2','-T1','-q','-o',str(target),str(src)],check=True)
  want=digest(src)
  with subprocess.Popen(['zstd','-q','-dc',str(target)],stdout=subprocess.PIPE)as proc:
   have=stream_digest(proc.stdout)
   assert proc.wait()==0 and have==want
  h['members'][name]=dict(raw_bytes=src.stat().st_size,raw_sha256=want,zst_bytes=target.stat().st_size,zst_sha256=digest(target))
  z.write(target,arcname=target.name);target.unlink()
 z.writestr('manifest.json',json.dumps(h,indent=2)+'\n')
with ZipFile(p,'r')as z:
 assert z.testzip() is None
 for name,m in h['members'].items():
  with z.open(name+'.zst') as f:assert stream_digest(f)==m['zst_sha256']
p.rename(output)
print('LIBRARY_OUTPUT='+json.dumps(str(output)))
print(json.dumps(dict(bundle_sha256=digest(output),bundle_bytes=output.stat().st_size,state_sha256=h['members']['scope.state']['raw_sha256'])))
