"""Build a sorted exact direct-tree subset. Every retained original row
has no fired flag according to the independent screen; replacements
remain untrusted until the direct Lean checker accepts them."""
from pathlib import Path
import subprocess,sys
src,badpath,replacements,ids,out=sys.argv[1:]
bad=set(map(int,Path(badpath).read_text().splitlines()))
def records(f):
 row=None;ls=[]
 for line in f:
  if line.startswith(b'R '):
   if row is not None:yield row,ls
   row=int(line.split()[1]);ls=[]
  if row is not None:ls.append(line)
 if row is not None:yield row,ls
with open(replacements,'rb') as f:replace=dict(records(f))
assert set(replace)<=bad
p=subprocess.Popen(['zstd','-dc',src],stdout=subprocess.PIPE) if src.endswith('.zst') else None
f=p.stdout if p else open(src,'rb')
g=subprocess.Popen(['zstd','-3','-q','-o',out],stdin=subprocess.PIPE)
accepted=[]
with open(ids,'w') as h:
 for i,ls in records(f):
  if i in bad:
   if i not in replace:continue
   ls=replace.pop(i)
  h.write(f'{i}\n');g.stdin.writelines(ls);accepted.append(i)
g.stdin.close();f.close()
assert not replace and accepted==sorted(set(accepted)) and g.wait()==0
if p:assert p.wait()==0
print(len(accepted))
