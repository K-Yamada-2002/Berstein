"""Package an audited but unfinished frozen-stage checkpoint. No claim
that the stage is complete or that any residual list can be advanced."""
from pathlib import Path
from hashlib import sha256
import json,sys,subprocess
out=Path(sys.argv[1]);stage=int(sys.argv[2]);audit=Path(f'global{stage}-partial.json')
d=json.loads(audit.read_text());assert d['stage']==stage and not d['stage_advanced']
fs={audit.name,f'global-active{stage}.txt',f'global{stage}-slices.json'}
for r in d['slices']:
    n=r['run']
    for ext in ('raw','log','status','time','driver'):
        fs.add(n+'.'+ext)
    a,b=r['processed_range']
    if not r['complete'] and b>a:
        name=n+'-prefix'
        subprocess.run([sys.executable,'-BS','snapshot-global-slice.py',n,f'global-active{stage}.txt',name],check=True,stdout=subprocess.DEVNULL)
        x=json.loads(Path(name+'.json').read_text())
        assert x['range']==r['processed_range'] and x['remaining']==r['deferred']
        fs.update(name+'.'+ext for ext in ('raw','log','json'))
for p in fs:assert Path(p).is_file(),p
stem=f'global-partial-stage{stage}'
(out/(stem+'-members.sha256')).write_text(''.join(sha256(Path(p).read_bytes()).hexdigest()+'  '+p+'\n'for p in sorted(fs)))
archive=out/(stem+'.tar.zst')
subprocess.run(['tar','--zstd','-cf',str(archive),*sorted(fs)],check=True)
raw=archive.read_bytes()
for p in out.glob(stem+'.tar.zst.part-*'):p.unlink()
parts=[]
for i in range(0,len(raw),180000):
    p=out/f'{stem}.tar.zst.part-{i//180000:03d}';p.write_bytes(raw[i:i+180000]);parts.append(p)
(out/(stem+'-archive.sha256')).write_text(sha256(raw).hexdigest()+'  '+archive.name+'\n'+''.join(sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n'for p in parts))
archive.unlink();print(stage,len(fs),len(raw),len(parts))
