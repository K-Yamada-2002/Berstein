from pathlib import Path
import json,hashlib,re
out=json.load(open('jan2-tools/r13-0-30000.aggregate.json'))
batch_files=['r13-persistent-30000-33342','r13-persistent-33343-50000']
all_ranges=[]
for name in batch_files:
 p=Path('jan2-tools')/(name+'.lean.log');bs=[]
 for l in p.read_text().splitlines():
  m=re.fullmatch(r'BATCH (\d+) (\d+): rows (\d+), boxes (\d+), donors (\d+), atoms (\d+), rejected 0',l)
  if m:bs.append(list(map(int,m.groups())))
 assert p.read_text().endswith('R13 persistent complete\n')
 assert all(r[1]-r[0]==r[2]for r in bs)
 all_ranges += [(r[0],r[1])for r in bs]
 out['full_rows']+=sum(r[2]for r in bs);out['full_atoms']+=sum(r[5]for r in bs);out['selected_boxes']+=sum(r[3]for r in bs);out['selected_donations']+=sum(r[4]for r in bs)
 out['runs'].append({'run':name+'-full-mask','batches':bs,'log_sha256':hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),'full_mask_sha256':'3a2dcb1528e362fafa0f4057c33f26e8331d7a9bbaa1a7d35e214bb5d0e0fb15'})
p=Path('jan2-tools/r13-33342-conditioned.lean.log')
m=re.search(r'R13 row 33342: boxes (\d+), accepted (\d+), rejected 0, atoms (\d+), full local closure true',p.read_text())
assert m
out['full_rows']+=1;out['full_atoms']+=int(m[3]);out['selected_boxes']+=int(m[1]);out['selected_donations']+=int(m[2])
out['runs'].append({'run':'r13-33342-conditioned','checked':1,'closed':1,'atoms':int(m[3]),'donors':int(m[2]),'boxes':int(m[1]),'log_sha256':hashlib.file_digest(p.open('rb'),'sha256').hexdigest()})
all_ranges.append((33342,33343));all_ranges.sort()
pos=30000
for a,b in all_ranges:assert a==pos;pos=b
assert pos==50000 and out['full_rows']==50000
out['range']=[0,50000]
Path('jan2-tools/r13-0-50000.aggregate.json').write_text(json.dumps(out,indent=2)+'\n')
print({k:v for k,v in out.items()if k!='runs'})
