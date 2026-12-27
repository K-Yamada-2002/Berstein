"""Extract only complete consecutive R records from a live or interrupted
zstd stream. The prefix remains an untrusted trace until a matching
selected-cached Lean run succeeds. Do not count the trailing partial row."""
from pathlib import Path
import sys,subprocess,hashlib,json
trace,ids,count,out=sys.argv[1:];count=int(count);p=Path(out)
expected=Path(ids).read_text().splitlines()[:count];assert len(expected)==count
proc=subprocess.Popen(['zstd','-dc',trace],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
enc=subprocess.Popen(['zstd','-3','-q','-o',str(p)+'.trace.zst.tmp'],stdin=subprocess.PIPE)
n=0;seen=False
try:
 for line in proc.stdout:
  if line.startswith(b'R '):
   if n==count:seen=True;break
   assert line.strip().decode()==f'R {expected[n]}',(n,line)
   n+=1
  assert n>0
  enc.stdin.write(line)
finally:
 enc.stdin.close()
 proc.stdout.close()
 proc.terminate()
 proc.wait()
 assert enc.wait()==0
assert seen and n==count,(seen,n)
Path(str(p)+'.trace.zst.tmp').rename(str(p)+'.trace.zst')
Path(str(p)+'.ids').write_text('\n'.join(expected)+'\n')
print(json.dumps(dict(rows=n,last_id=expected[-1],trace_sha256=hashlib.sha256(Path(str(p)+'.trace.zst').read_bytes()).hexdigest(),ids_sha256=hashlib.sha256(Path(str(p)+'.ids').read_bytes()).hexdigest())))
