import json,mmap,sys
from pathlib import Path
m=json.loads(Path('map.json').read_text());N=m['old_states'];W=m['W'];old=m['old'];K=len(old)
with open(sys.argv[1],'rb')as f,open(sys.argv[2],'wb')as g:
 a=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)
 offsets=[0]
 for i in range(N*N):
  for k in range(2*W):assert a.readline()
  offsets.append(a.tell())
 assert a.read(1)==b''
 for x in old:
  for y in old:
   i=x*N+y;g.write(a[offsets[i]:offsets[i+1]])
print('old rows',N*N*2*W,'new rows',K*K*2*W)
