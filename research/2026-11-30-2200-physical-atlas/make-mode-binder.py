from pathlib import Path
import sys
source,out=sys.argv[1:];s=Path(source).read_text()
a="bs=meta['languages']\nP=[{w[:k]for w in bans for k in range(len(w))}for bans in bs]\nO=meta['state_block']\nK=[{tuple(x):i for i,x in enumerate(meta['geometry'][O[s]:O[s+1]],O[s])}for s in (0,1)]\nN=len(meta[\"geometry\"][0][-1]); J=(Q(5,19),Q(19,24))"
b="""bs=meta['modes']
Lmode,Rmode=map(int,__import__('os').environ.get('ROOT_MODE_PAIR','01'))
K={tuple(x):i for i,x in enumerate(meta['geometry'])}
N=2; J=(Q(5,19),Q(19,24))"""
assert s.count(a)==1
s=s.replace(a,b)
a=" k=K[s].get((max((p for p in P[s] if w.endswith(p)),key=len),len(w)%2,w[-N:]))"
assert s.count(a)==1
s=s.replace(a," k=K.get((s,w[-N:],len(w)%2))")
s=s.replace(" assert good(p,0) and good(q,1)"," if not(good(p,Lmode) and good(q,Rmode)):continue")
s=s.replace("words(q,1)","words(q,Rmode)").replace("words(p,0)","words(p,Lmode)").replace("phys(a,0)","phys(a,Lmode)").replace("phys(b,1)","phys(b,Rmode)")
Path(out).write_text(s)
