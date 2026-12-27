from collections import deque
import sys
B=set(open(sys.argv[1]).read().split())
trie=[{}];fail=[0];out=[10**9]
for w in B:
 p=0
 for x in w:
  if x not in trie[p]:
   trie[p][x]=len(trie);trie.append({});fail.append(0);out.append(10**9)
  p=trie[p][x]
 out[p]=len(w)
q=deque(trie[0].values())
while q:
 s=q.popleft();out[s]=min(out[s],out[fail[s]])
 for x,p in trie[s].items():
  f=fail[s]
  while f and x not in trie[f]:f=fail[f]
  fail[p]=trie[f].get(x,0)
  q.append(p)
K=[]
for w in B:
 p=0;bad=False
 for x in w:
  while p and x not in trie[p]:p=fail[p]
  p=trie[p].get(x,0)
  if out[p]<len(w):bad=True;break
 if not bad:K.append(w)
with open(sys.argv[2],'w') as f:f.write('\n'.join(sorted(K))+'\n')
print(len(B),len(K),len(trie))
