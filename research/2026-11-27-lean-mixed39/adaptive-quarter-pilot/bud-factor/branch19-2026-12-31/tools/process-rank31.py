from pathlib import Path
from hashlib import sha256
import subprocess,json,sys
root=Path(__file__).resolve().parent
rank=int(sys.argv[1]);n=f'{rank:02d}';out=root/f'r{rank}safe';out.mkdir(exist_ok=True)
flags=root/'full-flags.txt'
bank=root.parent/'stage28/work19/protected-bank.txt'
one=root.parent/'stage27/work19/flag-only-native'
two=root.parent/'stage28/work19/hybrid-only-native'
def digest(p):
 h=sha256()
 with p.open('rb') as f:
  while b:=f.read(1<<20):h.update(b)
 return h.hexdigest()
assert digest(flags)=='ecae2636fa186bb0ce37c75db2fb705c95a858261b84d8d2fbc1177b00a22eea'
assert digest(bank)=='61852ca520d7c38501b01805d5acff3a8e9e49653bf7d5a3a43621928377484d'
assert digest(one)=='16e912ad1c6d1ff1b2e8010880a044d5bb7c792ba1849b50ca7d579a7fc974d1'
assert digest(two)=='9a5177fbd9702238aeecee9a327e0ee8f977fafcf049d98fabc305817e98abb4'
allids=[int(x) for x in (root/f'rank{n}.ids').read_text().splitlines()]
for receipt in sorted(root.glob(f'rank{n}-*.receipt.json'),key=lambda p:int(p.stem.split('-')[1])):
 base=receipt.name.removesuffix('.receipt.json')
 result=out/(base+'.safe.json')
 if result.exists():continue
 r=json.loads(receipt.read_text());assert r['rank']==rank and r['source_sha256']==digest(root/f'rank{n}.ids')
 for filename,h in r['sha256s'].items():assert digest(root/filename)==h,(filename,h)
 ids=[int(x) for x in (root/(base+'.ids')).read_text().splitlines()]
 assert ids==allids[r['start']:r['end']]
 trace=root/(base+'.trace.zst')
 prefix=out/base
 subprocess.run([sys.executable,'-B',str(root/'audit-tree-flags.py'),str(trace),str(prefix)],check=True)
 strict=set(map(int,Path(str(prefix)+'.strict-rows').read_text().splitlines()))
 bad=set(map(int,Path(str(prefix)+'.unprotected-rows').read_text().splitlines()))
 assert bad<=strict<=set(ids)
 modes={'clear':sorted(set(ids)-strict),'bank':sorted(strict-bad),'repair':sorted(bad)}
 data=dict(rank=rank,start=r['start'],end=r['end'],rows=len(ids),geometry_receipt_sha256=digest(receipt),trace_sha256=digest(trace),flags_sha256=digest(flags),bank_sha256=digest(bank),counts={k:len(v)for k,v in modes.items()},receipt={})
 for mode,vs in modes.items():
  ip=Path(str(prefix)+'.'+mode+'.ids');ip.write_text(''.join(f'{i}\n'for i in vs))
  if mode=='repair' or not vs:continue
  log=Path(str(prefix)+'.'+mode+'.lean.log')
  cmd=[str(one),str(flags),'/dev/stdin',str(ip)] if mode=='clear' else [str(two),str(flags),str(bank),'/dev/stdin',str(ip)]
  zstd=subprocess.Popen(['zstd','-dc',str(trace)],stdout=subprocess.PIPE)
  with log.open('wb') as f:
   proc=subprocess.run(cmd,stdin=zstd.stdout,stdout=f,stderr=subprocess.STDOUT)
  zstd.stdout.close();zc=zstd.wait()
  assert proc.returncode==0 and zc==0,(mode,proc.returncode,zc,log.read_text()[-1000:])
  assert f'{len(vs)} selected rows of {len(ids)} exact original rows' in log.read_text(),log.read_text()[-1000:]
  data['receipt'][mode]={'id_sha256':digest(ip),'log_sha256':digest(log)}
 result.write_text(json.dumps(data,indent=2)+'\n')
 print(base,data['counts'],flush=True)
