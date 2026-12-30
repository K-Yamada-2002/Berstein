"""Archive only completed, frozen outputs and explicit interrupted prefixes."""
from pathlib import Path
import subprocess,hashlib,sys,json
mode=sys.argv[1];assert mode in ('partial','final')
root=Path('.');out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
fs=set()
# Prior complete executed supplemental stages and exact handoff receipts.
fs.update(['normal-interrupted.raw','normal-interrupted.log','resume-stage0.json','resume-stage0-deferrals.txt','resume-jobs.txt','full-supp-reviewed.json','mixed-pilot-cold.json','pilot-reviewed.json','shard2cold-reviewed.json','ordinary-plan-0-3.json','partial-select-0a.json'])
for j in range(1,7):
 fs.update([f'stage{j}-reviewed.json',f'slice-trace-{j}.txt',f'active-{j+1}.txt'])
 for s in 'abcd':
  for ext in ('raw','log','status','time'):
   fs.add(f's{j}{s}.{ext}')
  fs.add(f's{j}{s}-reviewed.json')
# Earlier completed pilot and range2; evening range0a completion (with prior prefix).
for n in ['pilot','shard2cold','shard0aselect']:
 for ext in ['raw','log','status','time']:fs.add(f'{n}.{ext}')
# Immutable actual interrupted logs and prefixes, not accepted beyond explicit positives.
for n in ['shard0a','shard0b','shard1cold','shard1select','shard3a']:
 for ext in ['raw','log']:fs.add(f'{n}.{ext}')
for n in ['shard0a','shard0b','shard1','shard2','shard1cold','shard3a','shard3b']:
 fs.add(n+'-prefix.json');fs.add(n+'-resume.txt')
for n in ['shard1cold','shard0b']:
 fs.update([n+'-partial-prefix.json',n+'-partial-raw.txt',n+'-partial-resume.txt',n+'-partial-select.txt'])
fs.update(['shard0a-select.txt','shard3a-select.txt','shard1select-batch-prefix.json','shard1select-overlay-raw.txt','shard1select-overlay-log.txt','shard1selectb0-select.txt','shard1selectb1-select.txt'])
if mode=='final':
 # All mathematical runs must be finished or deliberately interrupted before
 # final packaging. Keep actual success/failure status and every frozen chain.
 for f in root.iterdir():
  if f.is_file() and f.name.startswith(('shard','pilot','partial-select')) and f.suffix in ('.raw','.log','.status','.time','.driver','.json','.txt'):
   fs.add(f.name)
 fs.update(['ordinary-replayed.json','shards-pending.txt'])
# Do not silently include live mutable output.
for f in sorted(fs):assert (root/f).is_file(),f
# Actual filenames and uncompressed byte hashes preserved.
manifest=''.join(hashlib.sha256((root/f).read_bytes()).hexdigest()+'  '+f+'\n'for f in sorted(fs))
(out/'receipt-members.sha256').write_text(manifest)
for prior in out.glob('receipts.tar.zst.part-*'):prior.unlink()
archive=out/'receipts.tar.zst'
subprocess.run(['tar','--zstd','-cf',str(archive),*sorted(fs)],check=True)
raw=archive.read_bytes(); parts=[]
for i in range(0,len(raw),200000):
 path=out/f'receipts.tar.zst.part-{i//200000:03d}';path.write_bytes(raw[i:i+200000]);parts.append(path)
(out/'receipt-archive.sha256').write_text(hashlib.sha256(raw).hexdigest()+'  receipts.tar.zst\n'+''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.name+'\n'for p in parts));archive.unlink()
print(mode,len(fs),'members',len(raw),'bytes',len(parts),'parts')
