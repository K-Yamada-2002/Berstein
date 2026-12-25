"""Focus at the thinnest coarse outer-cover bottlenecks."""
from bottlenecks import *
from concurrent.futures import ProcessPoolExecutor
from time import perf_counter

def trial(job):
    i,k,l,h=job
    rows=[]; t=perf_counter()
    for scale in ('1e-6','1e-8','1e-10','1e-12','1e-14','1e-16','1e-18','1e-20','1e-22'):
        sc=inward(scale)
        r=sweep(l,h,sc,1_000_000,True,False)
        top=r['low'][:5]
        rows.append(dict(scale=scale,n=r['n'],band=[l,h],low=top))
        if not top or top[0][0]==0: break
        # Do not zoom into an edge-only infinitesimal caused by clipping.
        t0=top[0][0]
        good=[(b-a,a,b) for k,a,b in top if k==t0 and a>l and b<h]
        if not good: good=[(b-a,a,b) for k,a,b in top if k==t0]
        width,l,h=max(good)
    return dict(i=i,rows=rows,elapsed=round(perf_counter()-t,3))

if __name__=='__main__':
    x=sweep(inward('-.281872'),inward('-.015696'),inward('.0005'),2_000_000,True,False)
    jobs=[(i,*r) for i,r in enumerate(x['low'][:24])]
    with ProcessPoolExecutor(max_workers=4) as pool:
        for result in pool.map(trial,jobs): print(json.dumps(result),flush=True)
