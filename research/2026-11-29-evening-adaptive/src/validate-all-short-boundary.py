from pathlib import Path
import json
exec(Path(__file__).with_name('mixed-shortlist.py').read_text().split('R=orbits(3)')[0])
R=orbits(3);E={r[0]:i for i,r in enumerate(R)}
rows=['131 132','113 121 122 123 313','121 122 123 131 313','113 213 313','131 213 313','113 121 122 132 232 233 313','123 131 223 323','112 131 212 213 223 323','121 122 131 313 323','112 131 223 313 323','121 131 223 313 323']
wordset=lambda key:set().union(*(set(w) for i,w in enumerate(R) if key>>i&1))
for target,strings in [('4.12',rows),('4.1',rows[:8]+rows[10:]+['112 131 212 223 313 323'])]:
 bound=Q(target)*S
 mins=[sum(1<<E[w] for w in s.split())for s in strings]
 assert all(not any((s&t)==t for t in mins if t!=s) for s in mins)
 ok=bytearray(any(x&m==m for m in mins)for x in range(1<<18))
 top=[x for x,y in enumerate(ok)if not y and all(ok[x|1<<i] for i in range(18) if not x>>i&1)]
 assert all(cap(wordset(s))[1]<=bound for s in mins)
 assert all(cap(wordset(s))[0]>bound for s in top)
 print(json.dumps(dict(target=target,pass_count=sum(ok),minimal_pass=len(mins),max_failure=len(top),pass_upto_three=sum(ok[x] for x in range(1<<18)if x.bit_count()<=3),minimal=[sorted(wordset(s)) for s in mins],failures=[sorted(wordset(s)) for s in top])))
