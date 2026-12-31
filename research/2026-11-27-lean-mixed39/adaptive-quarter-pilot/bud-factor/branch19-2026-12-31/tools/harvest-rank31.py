from pathlib import Path as P
import hashlib,json,re,sys
rank=int(sys.argv[1]);n=f'{rank:02d}';F=P(f'rank{n}.ids').read_text().splitlines()
sha=lambda p:hashlib.sha256(P(p).read_bytes()).hexdigest();source=sha(f'rank{n}.ids')
assert sha('../newnative/rank-batch-native')=='5cabac9f50269f0bae5a74e1a3d32b6cc7f7175ed25111e4fd8ebe477bc3fee0'
total=0
for mf in sorted(P('.').glob(f'rank{n}-regular31-*-*.manifest')):
 name=mf.stem;log=P(name+'.lean.log')
 if not log.is_file():continue
 manifest={p.split()[0]:p.split()[1]for p in mf.read_text().splitlines()};raw=log.read_bytes();lines=raw.decode().splitlines()
 if not raw.endswith(b'\n'):lines=lines[:-1]
 for line in lines:
  m=re.fullmatch(r'BATCH (\S+): \{ rows := (\d+), boxes := (\d+), donors := (\d+), leaves := (\d+), splits := (\d+) \}',line)
  if not m:continue
  ip=m[1];assert ip in manifest;base=ip.removesuffix('.ids')
  if P(base+'.receipt.json').exists():continue
  a,b=map(int,base.split('-')[1:]);s=json.loads(P(base+'.split31.json').read_text())
  assert s['rank']==rank and [s['start'],s['end']]==[a,b] and P(ip).read_text().splitlines()==F[a:b] and int(m[2])==b-a
  assert sha(ip)==s['ids_sha256'] and sha(manifest[ip])==s['uncompressed_sha256'] and sha(base+'.trace.zst')==s['compressed_sha256']
  P(base+'.lean.log').write_text(line+'\n');P(base+'.exit').write_text('0\n')
  files=[ip,base+'.trace.zst',base+'.lean.log',base+'.split31.json',base+'.exit']
  j=dict(rank=rank,start=a,end=b,rows=int(m[2]),boxes=int(m[3]),donors=int(m[4]),leaves=int(m[5]),splits=int(m[6]),source_sha256=source,sha256s={p:sha(p)for p in files},mode='selected-cached-regular-batch',manifest_sha256=sha(mf))
  P(base+'.receipt.json').write_text(json.dumps(j,indent=2)+'\n');total+=b-a;print(base,b-a,flush=True)
print('new complete geometry',total)
