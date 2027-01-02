from pathlib import Path
import hashlib,json
p=Path('work19');names=['rank04-jan2-aggregate.json','audit-rank4-jan2.py','emit-next-repair.sh','rank04.ids']
for f in sorted(p.glob('rank04-*.receipt.json')):
 r=json.loads(f.read_text())
 if r['start']<205000:continue
 base=f.name.removesuffix('.receipt.json')
 names += [f.name,*r['sha256s']]
 names += [str(q.relative_to(p))for q in (p/'r4safe').glob(base+'.*')]
 if r['mode'].endswith('retry'):names += [base+'.retry.manifest',base+'.retry.lean.log',base+'.retry.exit',base+'.retry.progress.log']
for base in ['rank04-jan2-repair-old-d','rank04-jan2-repair-old-e','rank04-jan2-repair-old-f']:
 names += [str(q.relative_to(p))for q in p.glob(base+'.*')]
names=sorted(set(names))
with (p/'jan2-rank4-final-members.sha256').open('w')as f:
 for n in names:
  q=p/n;assert q.is_file()
  f.write(hashlib.file_digest(q.open('rb'),'sha256').hexdigest()+'  '+n+'\n')
(p/'jan2-rank4-final-files.txt').write_text('\n'.join(names+['jan2-rank4-final-members.sha256'])+'\n')
print(len(names))
