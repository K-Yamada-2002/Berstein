"""Generate the exact outer-cover experiment in a distinct narrow window."""
from pathlib import Path
s=Path("near-floor-outer.py").read_text()
p=s.index('for m in range(2,13):');q=s.index('P=sorted(',p)
s=s[:p]+'''from bisect import bisect_right
def upper_cut(l):
 old=sorted(ban)
 @cache
 def legal(n):
   if not n:return ['']
   return [w+d for w in legal(n-1) for d in D
      if not any(x in '3'+w+d for x in old)]
 for k in range(1,l-1):
  A=legal(k);b=sorted((hb(w)[0],w) for w in legal(l-1-k))
  nums=[t for t,w in b]
  for a in A:
   j=bisect_right(nums,B-3-hb(a)[0])
   for _,w in b[j:]:
    text=a[::-1]+'3'+w
    if not any(x in text for x in old):ban.setdefault(text,k)
 assert all(w[::-1] in ban for w in ban)
 print('cuts',l,len(ban),flush=True)
for m in range(3,15):upper_cut(m)
'''+s[q:]
s=s.replace('range(41)','range(62)').replace('for _ in range(44):','for _ in range(58):')
s=s.replace("Path('outer.json')","Path('outer-q-near-w17.json')")
Path('slim-outer-generated.py').write_text(s)
