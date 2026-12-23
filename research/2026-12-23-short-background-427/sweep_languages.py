import sys,random
from pathlib import Path
B=next(q for q in Path(__file__).resolve().parents if (q/'research/2026-12-20-width').is_dir())/'research'/'2026-12-20-width'
sys.path.insert(0,str(B/'search'));sys.path.insert(0,str(B))
from languages import large_window, reduce_bans, estimates, digits
from functools import lru_cache
def choose(target,length,seed):
    rng=random.Random(seed)
    words, lg=reduce_bans(["1313","3131","21312"])
    for _ in range(70):
        high,u,v=large_window(words)
        if high<=target+1e-13:return high,words
        @lru_cache(None)
        def ext(w):
            return [float(lg.endpoint_outer(digits(w),m)[int(not m)]) for m in (True,False)]
        candidates=[]
        for j in range(1,length-1):
            for k in range(1,length-j):
                a,b=u[:j],v[:k];w=a[::-1]+"3"+b
                x,X=ext(a);y,Y=ext(b)
                if x+y+3>target+1e-12: key=(0,len(w)+rng.random()*2.9,abs(j-k),-x-y)
                elif len(w)==length:key=(1,(target-3-x-y)/max(X+Y-x-y,1e-15)+rng.random()*.4,abs(j-k))
                else:continue
                candidates.append((key,w))
        _,w=min(candidates)
        words,lg=reduce_bans(words+[w,w[::-1]])
    return None
if __name__=='__main__':
 seen=set()
 for target in (4.27,4.265,4.26,4.255,4.25,4.245,4.24,4.23,4.21,4.2):
    for length in (6,7,8,9):
     for seed in (0,1,2,3,4):
        try:r=choose(target,length,seed)
        except (ValueError,AssertionError,TypeError):continue
        if r is None:continue
        high,words=r
        if tuple(words) in seen:continue
        seen.add(tuple(words))
        try: est=estimates(words)
        except (AssertionError,TypeError):continue
        print(target,length,seed,high,*est,len(words),*words,flush=True)
