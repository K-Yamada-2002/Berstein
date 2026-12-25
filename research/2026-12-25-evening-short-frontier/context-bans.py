from functools import lru_cache
adj=[tuple(map(int,l.split()[:3]))for l in open('state/chart').read().splitlines()[1:35]]
@lru_cache(None)
def ends(w):
    v=set(range(34))
    for d in w:v={adj[i][int(d)-1]for i in v if adj[i][int(d)-1]>=0}
    return v
def sync(i,word):
    todo=[''];bans=[]
    for depth in range(12):
        nxt=[]
        for w in todo:
            if i not in ends(w):continue
            if ends(w)=={i}:bans.append(w+word);continue
            nxt.extend(d+w for d in '123')
        todo=nxt
        if not todo:break
    else:raise Exception('not synchronized')
    return sorted(set(bans),key=lambda w:(len(w),w))
for i,w in [(15,'3'),(20,'1'),(17,'11'),(17,'313'),(32,'3231')]:
    b=sync(i,w);print(i,w,len(b),b)
