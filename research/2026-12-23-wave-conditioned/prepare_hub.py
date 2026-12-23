import sys
sys.path.insert(0,'research/2026-12-20-width')
from chart import Chart,UNIT
mode=sys.argv[1]
if mode=='wave':
 B="111312 12131 13121 1313 213111 21312 3131".split()
else:
 assert mode=='cp26'
 B="11131112 11131113 1312 1313 21113111 2131 31113111 3131".split()
c=Chart(B,80 if mode=='wave'else 64,64,'2.42',split=('11','12','21','111'))
print(c.n,UNIT)
for i,(row,r,ends)in enumerate(zip(c.edges,c.shapes,c.ends)):print(*row,*r,*ends,''.join(map(str,c.reps[i])),c.partial[i])
