from collections import defaultdict
from pathlib import Path
import sys
base=Path(__file__).parent
old=Path(sys.argv[1])
lines=old.read_text().splitlines()
previous=[tuple(map(int,s.split())) for s in lines[1:]]
assert len(previous)==int(lines[0])
lo,hi=4127328000000,4216371000000
assert all(lo<=a<b<=hi for a,b in previous)
previous.sort()
assert all(b<=c for (a,b),(c,d) in zip(previous,previous[1:]))
end=lo
missing=[]
for a,b in previous:
    if a>end:missing.append((a-end,end,a))
    end=max(end,b)
if end<hi:missing.append((hi-end,end,hi))
missing.sort(reverse=True)
initial=[tuple(map(int,s.split())) for s in (base/'initial-gaps.txt').read_text().splitlines()]
assert initial==missing[:100]
new=defaultdict(list)
for name in ['adaptive120.cells','center-wide.cells']:
    for s in (base/name).read_text().splitlines():
        if s.startswith('CELL '):
            _,a,b,d,*_=s.split(); new[(int(a),int(b))].append(int(d))
assert all(sorted(v)==[1,2] for v in new.values())
new=sorted(new)
assert all(b<=c for (a,b),(c,d) in zip(new,new[1:]))
assert all(any(c<=a<b<=d for _,c,d in missing) for a,b in new)
width=sum(b-a for a,b in new)
assert width==58895056
oldwidth=sum(b-a for a,b in previous)+4127328000000-4100000000000+4520000000000-4216371000000
assert oldwidth==367876750000
print('new bands',len(new),'width',width,'new total V width',oldwidth+width,'coverage percent',100*(oldwidth+width)/420000000000)
