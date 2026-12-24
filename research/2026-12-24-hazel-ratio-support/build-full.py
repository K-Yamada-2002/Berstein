from pathlib import Path
import lzma,json,hashlib
import sys
q=Path(sys.argv[1]);h=Path(sys.argv[2]);out=Path(sys.argv[3])
c=json.loads((h/'state-map.json').read_text());cfg=json.loads((q/'hazel.json').read_text())
raw=(q/'hazel.txt.xz').read_bytes();assert hashlib.sha256(raw).hexdigest()==cfg['sha256']
old=lzma.decompress(raw)
rows=old.splitlines(keepends=True);N=c['old_states'];W=c['width'];assert len(rows)==N*N*2*W
with out.open('wb')as f:
 for i,j in c['states']:
  for ii,jj in c['states']:
   st=2*(j*N+jj)*W
   f.writelines(rows[st:st+2*W])
print('rows',len(c['states'])**2*2*W,'source compressed SHA',cfg['sha256'])
