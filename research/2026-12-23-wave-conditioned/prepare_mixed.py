from pathlib import Path
import sys,json
sys.path.insert(0,'research/2026-12-20-width')
from chart import Chart,UNIT,ratio_cuts
A="111312 12131 13121 1313 213111 21312 3131".split()
B=json.loads(Path('research/2026-12-20-width/maxima.json').read_text())['cp18']['bans']
group=sys.argv[1] if len(sys.argv)>1 else '23'
c,d=[Chart(b,64,64,'2.42',memory=1,group=group)for b in(A,B)]
N=c.n+d.n
print(N,UNIT)
for C,off in ((c,0),(d,c.n)):
 for i,(row,r,ends) in enumerate(zip(C.edges,C.shapes,C.ends)):
    print(*(v+off if v>=0 else v for v in row),*r,*ends,
          ''.join(map(str,C.reps[i])) if i<len(C.reps) else '-',
          C.partial[i]+off if C.partial[i]>=0 else -1)
if group=='23+12':
 print(*(v+off if v>=0 else v for C,off in((c,0),(d,c.n))for v in C.second))
print('split',c.n,'N',N,file=sys.stderr)
