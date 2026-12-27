"""Retain exact requested R records from an existing trace, byte-for-byte."""
from pathlib import Path
import subprocess,sys
src,ids,out=map(Path,sys.argv[1:])
wanted=list(map(int,ids.read_text().splitlines()))
assert wanted==sorted(set(wanted))
check=set(wanted);found=[]
proc=subprocess.Popen(['zstd','-dc',str(src)],stdout=subprocess.PIPE) if src.suffix=='.zst' else None
f=proc.stdout if proc else src.open('rb')
p=subprocess.Popen(['zstd','-3','-q','-o',str(out)],stdin=subprocess.PIPE) if out.suffix=='.zst' else None
g=p.stdin if p else out.open('wb')
keep=False
for line in f:
 if line.startswith(b'R '):
  row=int(line.split()[1]);keep=row in check
  if keep:found.append(row)
 if keep:g.write(line)
g.close();f.close()
if p:assert p.wait()==0
if proc:assert proc.wait()==0
assert found==wanted
print(len(found))
