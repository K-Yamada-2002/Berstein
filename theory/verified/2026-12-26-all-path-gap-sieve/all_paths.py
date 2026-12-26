"""Direct semidecision of right M-gaps for 4<t<4.4, all viable paths.
Exact arithmetic; detects strict comparisons only, reports unresolved equality.
Uses independent_sieve.py's finite word arithmetic and prefix-set extremum solver.
"""
from cf_arithmetic import F,sha256,solve,bounds,strike,expand
import json,sys
def graph(B):
    S=sorted({''}|{w[:i] for w in B for i in range(1,len(w))})
    g={s:[] for s in S}; rev={s:[] for s in S}
    # Build suffixes incrementally instead of scanning every word.
    for s in S:
        for d in '123':
            w=s+d
            if any(w[i:] in B for i in range(len(w))): continue
            q=next(w[i:] for i in range(len(w)+1) if w[i:] in g)
            g[s].append((d,q));rev[q].append((d,s))
    C=set(S)
    while True:
        new={s for s in C if any(n in C for d,n in g[s]) and any(n in C for d,n in rev[s])}
        if new==C:break
        C=new
    return [{s:[(d,n) for d,n in G[s] if n in C] for s in C} for G in (rev,g)],len(S)
def run(t,cap):
    t=F(t); B=set(); U=F(22,5)
    for k in range(cap+1):
        (rev,g),raw=graph(B); peaklo=F(0); peakhi=F(0); new={}
        left={s:solve(rev,s) for s in g}
        right={s:solve(g,s) for s in g}
        for s in g:
            for digit,q in g[s]:
                if digit!='3':continue
                x,y=left[s],right[q]
                l,h=bounds(x);p,z=bounds(y)
                L,H=3+l+p,3+h+z
                peaklo=max(peaklo,L);peakhi=max(peakhi,H)
                if L>t:
                    w,v=strike(expand(x,400),expand(y,400),t)
                    for w in (w,w[::-1]):
                        assert w not in B
                        new[w]=max(new.get(w,0),v)
                elif not H<t:
                    return dict(point=str(t),status='undecided arithmetic',rounds=k,bans=len(B),states=len(g))
        if not new or k==cap:break
        B.update(new);U=min(U,min(new.values()))
    result=dict(point=str(t),rounds=k,bans=len(B),states=len(g),raw=raw,status='unknown' if new else 'gap_M',
       peaklo=str(peaklo),peakhi=str(peakhi),next_bound=str(U),
       hash=sha256('\n'.join(sorted(B)).encode()).hexdigest())
    if new: result['further_bans']=len(new)
    else:
        assert peakhi<t<U
        result['banned_words']=sorted(B)
    return result
if __name__=='__main__':
    cap=int(sys.argv[1])
    for t in sys.argv[2:]: print(json.dumps(run(t,cap)),flush=True)
