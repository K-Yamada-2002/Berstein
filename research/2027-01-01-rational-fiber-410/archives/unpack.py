#!/usr/bin/env python3
"""Verify part and concatenation hashes; extract only the listed certificate members."""
from pathlib import Path
import json,hashlib,tempfile,subprocess
root=Path(__file__).resolve().parent.parent;I=json.load(open(root/'archives/index.json'));sha=lambda p:hashlib.file_digest(Path(p).open('rb'),'sha256').hexdigest()
with tempfile.TemporaryDirectory(prefix='berstein-receipts-')as tmp:
 arc=Path(tmp)/'receipts.tar.zst'
 for group in I['archives']:
  with arc.open('wb')as f:
   for part in group['parts']:
    p=root/part['path'];assert p.stat().st_size==part['bytes'] and sha(p)==part['sha256'];f.write(p.read_bytes())
  assert arc.stat().st_size==group['concatenated_bytes']and sha(arc)==group['concatenated_sha256']
  files=subprocess.check_output(['tar','--zstd','-tf',str(arc)],text=True).splitlines();expected=[x['path']for x in group['members']];assert files==expected
  for name in files:assert not Path(name).is_absolute()and '..'not in Path(name).parts
  subprocess.run(['tar','--zstd','-xf',str(arc),'-C',str(root)],check=True)
  for m in group['members']:
   p=root/m['path'];assert p.stat().st_size==m['bytes'] and sha(p)==m['sha256']
  print('verified and extracted',group['group'],len(files),'members')
