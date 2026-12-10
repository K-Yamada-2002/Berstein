import re,sys
from pathlib import Path
a,b=map(Path,sys.argv[1:]);t=a.open().readline().split();lo,hi,n=map(int,[t[3],t[4],t[5]])
lost=[]
for l in b.open():
 if m:=re.match(r'uncovered adopted row\(s\): geometry=(\d+) bin=(-?\d+) types=([0-9,]+) vertices=',l):
  g,k,ts=m.groups();base=(int(g)*(hi-lo+1)+int(k)-lo)*n
  lost.extend(base+int(t) for t in ts.strip(',').split(','))
assert len(lost)==len(set(lost))
print(*lost,sep='\n')
