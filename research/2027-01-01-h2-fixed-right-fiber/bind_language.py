import json
from collections import defaultdict,deque
from pathlib import Path
D=json.load(open(Path(__file__).resolve().parent/'language.json'))
assert D['rules']==[[[8,11,13,22,27,30,31,33],'2','11312112',''],[[7,18,19,20],'1','21311231','']];
A=D['edges']; bans=D['bans']; rules=D['rules']; n=len(A)
# Compute literal words by composing transition functions, not using the author's pattern table.
# Stop when every surviving state maps to the specified destination.
def rec(dest,s,fun):
 st=set(fun)-{-1}
 if dest not in st:return
 if st=={dest}:yield s;return
 assert len(s)<12
 for d in range(3):
  f=tuple(-1 if A[i][d]<0 else fun[A[i][d]] for i in range(n))
  yield from rec(dest,str(d+1)+s,f)
trig=defaultdict(set)
for starts,before,core,ends in rules:
 for i in starts:
  for end in ends.split(','):trig[i].add(before+core+end)
words=sorted({s+w for i,ws in trig.items()for w in ws for s in rec(i,'',tuple(range(n)))})
# Independent longest-suffix automaton: literal words become rejecting terminal transitions.
def automaton(words):
 prefixes=sorted({w[:i]for w in words for i in range(len(w))},key=lambda s:(-len(s),s))
 def step(s,d):
  t=s+str(d)
  if any(t.endswith(w)for w in words):return None
  return next(w for w in prefixes if t.endswith(w))
 def read(w):
  s=''
  for d in w:s=step(s,d);assert s is not None
  return s
 return step,read
step,read=automaton(bans)
def product(seeds,a,b):
 seen=set(seeds); q=deque(seeds); edges=0
 while q:
  i,j=q.popleft()
  for d in (1,2,3):
   x,y=a(i,d),b(j,d)
   assert (x is None)==(y is None),(i,j,d,x,y)
   if x is None:continue
   edges+=1
   if (x,y)not in seen:seen.add((x,y));q.append((x,y))
 return len(seen),edges
def chart(i,d):
 j=A[i][d-1]; return j if j>=0 else None
baseprod=product([(i,read(w))for i,w in enumerate(D['reps'])],chart,step)
# Use literal independent monitor with a set of (original word, position) obligations.
# Canonical suffixes are used only to quotient states; each digit drops nonmatching duties.
def monitor(s,d):
 i,p=s; j=chart(i,d)
 if j is None:return None
 tails=tuple(sorted({w[1:]for w in set(p)|trig[i] if w[0]==str(d)}))
 if '' in tails:return None
 return j,tails
ls,lr=automaton(bans+words)
roots=[(1,()),(32,())]; rootlit=[lr('111111'),lr('1231')]
compare=product(list(zip(roots,rootlit)),monitor,ls)
print('base',baseprod,'root monitor/literal product',compare,'extra',len(words),file=__import__('sys').stderr)
assert D['extra']==words and D['base_product']==list(baseprod) and D['root_product']==list(compare)
print(json.dumps(dict(base_product=baseprod,root_product=compare,literal_bans=len(bans)+len(words)),indent=2))
