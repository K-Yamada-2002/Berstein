"""Independent raw-word audit of the finite-memory union hull and guards.

No quotient, recurrence matrices, or existing checker is imported.
"""
from itertools import product
from fractions import Fraction as F
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
FORCED=("131","2313","21322","21323")
def sym(words):return sorted(set(words)|{x[::-1] for x in words})
A=sym(FORCED+("1123121","2123121"))
B=sym(FORCED+("1123121","1231212","1231213"))

def raw(bans):
    n=max(map(len,bans))-1
    # Full suffix words, then prune both ends. No DFA minimization.
    words=[''.join(w) for w in product('123',repeat=n)]
    legal=lambda w: not any(x in w for x in bans)
    live={w for w in words if legal(w)}
    adj={w:{d:(w+d)[-n:] for d in '123' if legal(w+d)} for w in live}
    while True:
        incoming={v for w in live for v in adj[w].values() if v in live}
        nxt={w for w in incoming if any(v in live for v in adj[w].values())}
        if nxt==live:break
        live=nxt
    return {w:{d:v for d,v in adj[w].items() if v in live} for w in sorted(live)}

def observed(G, depth):
    present={''}; fronts={'':set(G)}
    for k in range(1,depth+1):
        nxt={}
        for w,states in fronts.items():
            for d in '123':
                dest={G[s][d] for s in states if d in G[s]}
                if dest:nxt[w+d]=dest
        present.update(nxt);fronts=nxt
    return present
def outer(w):
    lo,hi=F(0),F(1)
    for d in w[::-1]:lo,hi=1/(int(d)+hi),1/(int(d)+lo)
    return lo,hi
def raw_maximum(G):
    # In a full suffix graph for a reversal-symmetric language, the past
    # starts with the reversed suffix itself. Thereafter its legal
    # continuation is a forward path from that reversed suffix.
    # Avoid any quotient or nondeterministic reverse-state set.
    from functools import lru_cache
    @lru_cache(None)
    def greedy(v,word=''):
        for k in range(46):
            d=(min if (len(word)%2)==0 else max)(G[v])
            word+=d;v=G[v][d]
        return outer(word)
    ans=[]
    for u,row in G.items():
        if '3' in row:
            a,b=greedy(u[::-1],u[::-1])
            c,d=greedy(row['3'])
            ans.append((3+a+c,3+b+d,u))
    return [str(max(r[i] for r in ans)) for i in (0,1)]
def main():
    ga,gb=raw(A),raw(B)
    obs=observed(ga,10)|observed(gb,10)
    out={}
    for m in range(7,11):
        bad=[]
        for k in range(1,m+1):
            if k==1: candidates='123'
            else:candidates=[w+d for w in obs if len(w)==k-1 for d in '123']
            for w in candidates:
                if w not in obs and w[:-1] in obs and w[1:] in obs:bad.append(w)
        bad=sorted(set(bad))
        expected=json.loads((HERE/f'blend{m}.json').read_text())['bans']
        if m<=9:
            assert bad==expected
        else:
            assert set(bad)-set(expected)=={'1213212132','2312123121'}
            assert set(expected)<=set(bad)
        if m<=8:
            G=raw(bad); lo,hi=raw_maximum(G)
            assert (F(hi)<F('4.09999')) == (m>=8)
            if m==7: assert F(lo)>F('4.1')
            out[m]={'bans':bad,'raw_states':len(G),'lower':lo,'upper':hi}
        else:
            # At m=9 the language is identical. At m=10 it is a subset.
            assert set(out[8]['bans'])<=set(bad)
            out[m]={'bans':bad,'upper_from_m8':out[8]['upper']}
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
