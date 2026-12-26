from pathlib import Path
import json
P=Path('union4300')
pending=[tuple(map(int,l.split()))for l in (P/'filtered27.pending.txt').read_text().splitlines()]
assert len(pending)==len(set(pending))==83479
found=set();counts=[]
for f in ('pending-outer3.jsonl','pending-outer4.jsonl'):
 a=[(x['row'],x['atom'])for x in map(json.loads,(P/f).read_text().splitlines())]
 assert len(a)==len(set(a)) and not found.intersection(a) and set(a)<=set(pending)
 found|=set(a);counts.append(len(a))
assert counts==[3805,1775]
print(json.dumps({'frozen_pending_atoms':len(pending),'depth3':counts[0],'extra_depth4':counts[1],'distinct_necessary_chart_holes':len(found)}))
