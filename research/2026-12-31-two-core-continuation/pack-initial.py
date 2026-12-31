"""Archive only immutable actual ordinary and no-reuse partial receipts.
Source scripts and small summary are separately committed; full plan and
rank inputs are regenerated from exact pinned sources."""
from pathlib import Path
from hashlib import sha256
import json,subprocess,sys
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True);D=json.load(open('global-initial-manifest.json'));fs={'ranges.json','pair1-split.json','pair5-split.json','global-initial-manifest.json','global-initial-audit.json','global-active0.txt','shape-pilot2-pending.txt','supp-pilot-audit.json','fast-supp-pilot-audit.json','supp-pilot.raw','supp-pilot.log','supp-pilot.status','supp-pilot.time','fast-supp-pilot.raw','fast-supp-pilot.log','fast-supp-pilot.status','fast-supp-pilot.time','shape-pilot2-audit.json','shape-pilot2.raw','shape-pilot2.log','shape-pilot2.status','shape-pilot2.time','bundle-pilot-audit.json','bundle-pilot.raw','bundle-pilot.log','bundle-pilot.status','bundle-pilot.time','pair0-supp-split.json','pair2-supp-split.json','pair1-initial-audit.json','pair1-initial-pending.txt','pair3-oom-audit.json','pair0-oom-audit.json','pair2-cut-audit.json','protect-pilot.txt','protect-pilot.raw','protect-pilot.log'}
def add(n,exts):
 for ext in exts:
  p=Path(n+ext)
  if p.exists():fs.add(str(p))
for t in D['ranges']:
 if 'direct'in t:add(t['direct'],['.raw','.log','.status','.json','-pending.txt'])
 else:
  add(t['prefix'],['.log','.json','-pending.txt'])
  for q in t['spans']:add(q['run'],['.log','.json','-pending.txt','.raw','.status','.time','.driver'])
 for v in t.get('supp',[]):
  fs.add(v['input']);add(v['run'],['.raw','.log','.json','-pending.txt','-audit.json','.status','.time'])
  # Actual original driver/status/time remain separate from the immutable snapshot.
  d=json.load(open(v['run']+'.json'));add(d['run'],['.status','.time','.driver'])
for v in sorted(fs):assert Path(v).is_file(),v
(out/'initial-members.sha256').write_text(''.join(sha256(Path(p).read_bytes()).hexdigest()+'  '+p+'\n'for p in sorted(fs)));archive=out/'initial-receipts.tar.zst';subprocess.run(['tar','--zstd','-cf',str(archive),*sorted(fs)],check=True);raw=archive.read_bytes();parts=[]
for i in range(0,len(raw),180000):
 p=out/f'initial-receipts.tar.zst.part-{i//180000:03d}';p.write_bytes(raw[i:i+180000]);parts.append(p)
(out/'initial-archive.sha256').write_text(sha256(raw).hexdigest()+'  initial-receipts.tar.zst\n'+''.join(sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n'for p in parts));archive.unlink();print(len(fs),len(raw),len(parts))
