"""Credit only exact complete BATCH receipts from the regular-file native
checker. Never credit a process prefix or same-batch partial progress."""
from pathlib import Path as P
import hashlib,json,re
sha=lambda p:hashlib.file_digest(P(p).open('rb'),'sha256').hexdigest()
F=P('rank06.ids').read_text().splitlines()
source=sha('rank06.ids');assert source=='7031a4cf4e4b648c05178ec47db9fe0ae9f14dfea10a69e0bf7c98c38396369e'
assert sha('../newnative/rank-batch-native')=='5cabac9f50269f0bae5a74e1a3d32b6cc7f7175ed25111e4fd8ebe477bc3fee0'
n=0
for i in range(2):
 name=f'rank06-regular31-{i}'
 manifest={p.split()[0]:p.split()[1]for p in P(name+'.manifest').read_text().splitlines()}
 raw=P(name+'.lean.log').read_bytes(); lines=raw.decode().splitlines()
 if not raw.endswith(b'\n'):lines=lines[:-1]
 for line in lines:
  m=re.fullmatch(r'BATCH (\S+): \{ rows := (\d+), boxes := (\d+), donors := (\d+), leaves := (\d+), splits := (\d+) \}',line)
  if not m:continue
  ip=m[1];assert ip in manifest;base=ip.removesuffix('.ids')
  if P(base+'.receipt.json').exists():continue
  a,b=map(int,base.split('-')[1:])
  ss=json.loads(P(base+'.split31.json').read_text());assert ss['start']==a and ss['end']==b and ss['rank']==6
  assert P(ip).read_text().splitlines()==F[a:b] and int(m[2])==b-a
  assert sha(ip)==ss['ids_sha256'] and sha(manifest[ip])==ss['uncompressed_sha256']
  assert sha(base+'.trace.zst')==ss['compressed_sha256']
  P(base+'.lean.log').write_text(line+'\n')
  P(base+'.exit').write_text('0\n')
  files=[ip,base+'.trace.zst',base+'.lean.log',base+'.split31.json',base+'.exit']
  j=dict(rank=6,start=a,end=b,rows=int(m[2]),boxes=int(m[3]),donors=int(m[4]),leaves=int(m[5]),splits=int(m[6]),source_sha256=source,
   sha256s={p:sha(p)for p in files},mode='selected-cached-regular-batch',manifest_sha256=sha(name+'.manifest'))
  P(base+'.receipt.json').write_text(json.dumps(j,indent=2)+'\n')
  n+=b-a;print(base,b-a,flush=True)
print('new complete geometry rows',n)
