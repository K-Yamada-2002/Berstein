from pathlib import Path
from hashlib import sha256
import json,subprocess,sys
out=Path(sys.argv[1]);last=int(sys.argv[2]);fs=set()
for j in range(last+1):
 p=Path(f'global{j}-audit.json');d=json.loads(p.read_text());assert d['stage']==j
 fs.update([p.name,f'global-active{j}.txt',f'global-active{j+1}.txt',f'global{j}-slices.json'])
 for r in d['slices']:
  for ext in (['raw','log','json'] if 'original_range' in r else ['raw','log','status','time','driver']):fs.add(r['run']+'.'+ext)
for p in sorted(fs):assert Path(p).is_file(),p
(out/'global-members.sha256').write_text(''.join(sha256(Path(p).read_bytes()).hexdigest()+'  '+p+'\n'for p in sorted(fs)));archive=out/'global-receipts.tar.zst';subprocess.run(['tar','--zstd','-cf',str(archive),*sorted(fs)],check=True);raw=archive.read_bytes();parts=[]
for p in out.glob('global-receipts.tar.zst.part-*'):p.unlink()
for i in range(0,len(raw),180000):
 p=out/f'global-receipts.tar.zst.part-{i//180000:03d}';p.write_bytes(raw[i:i+180000]);parts.append(p)
(out/'global-archive.sha256').write_text(sha256(raw).hexdigest()+'  global-receipts.tar.zst\n'+''.join(sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n'for p in parts));archive.unlink();print(last,len(fs),len(raw),len(parts))
