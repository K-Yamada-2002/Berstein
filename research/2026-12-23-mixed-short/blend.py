"""Finite-memory hull of union A ∪ B: no switching without context checks."""
from fractions import Fraction as F
from collections import deque
from pathlib import Path
from itertools import product
import sys,json,time
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'2026-12-19-kf-obstructions'))
from language import Language,cf_outer
sys.path.insert(0,str(ROOT/'2026-12-20-width'))
import chart
sys.path.insert(0,str(ROOT/'2026-12-20-levels'))
import levels

def sym(w):
    return sorted(set(w)|{x[::-1] for x in w})
COMMON=sym("131 2313 21322 21323".split())
A=sym(COMMON+"1123121 2123121".split())
B=sym(COMMON+"1123121 1231212 1231213".split())
# Generate subwords excluded by both languages, not merely each long word.
# The shortest obstruction consists of a minimal A-ban and a B-ban, possibly overlapping.
# Enumerating all A-legal-or-B-legal extensions also catches nonoverlap.
def blend(maxlen):
    bad=set()
    def adm(w,b):return all(x not in w for x in b)
    # Direct expansion: stop only at first prefix illegal for both.
    front=['']
    for depth in range(1,maxlen+1):
        nxt=[]
        for u in front:
            for d in '123':
                v=u+d
                if adm(v,A) or adm(v,B): nxt.append(v)
                # v[:-1] legal in at least one; check suffix.
                elif adm(v[1:],A) or adm(v[1:],B): bad.add(v)
        front=nxt
    return sorted(bad)
def maxima(bans):
    # All live graph states. For a 3-edge i->j, tail maxima on both
    # sides are independently realized on the reverse and forward graphs.
    lg=Language([1,2,3],[[int(x) for x in w] for w in bans])
    live=set(lg.states)
    while True:
        new={t for i in live for d in lg.digits if (t:=lg.step(i,d)) in live}
        if new == live: break
        live=new
    ed={i:{d:lg.step(i,d) for d in lg.digits if lg.step(i,d) in live} for i in live}
    rev={i:{} for i in live}
    for i,row in ed.items():
        for d,j in row.items():rev[j].setdefault(d,set()).add(i)
    def greedy_rev(i, depth=60):
        curr={i}; w=[]
        for k in range(depth):
            d=(min if k%2==0 else max)({d for j in curr for d in rev[j]})
            curr={ii for j in curr for ii in rev[j].get(d,set())}
            w.append(d)
        return w
    vals=[]
    for i in sorted(live):
        if 3 not in ed[i]:continue
        j=ed[i][3]
        l=greedy_rev(i)
        r=lg.extremal_tail(j,False).digits(60)
        a,b = cf_outer(l); c,d=cf_outer(r)
        vals.append((3+b+d,3+a+c,''.join(map(str,l[:25]))+'*3'+''.join(map(str,r[:25])),i,j))
    lo=max(x[1] for x in vals); hi=max(x[0] for x in vals)
    best=max(vals)
    return {"states":len(live),"edges":sum(len(r) for r in ed.values()),"maximum_float":float(hi),"lower":str(lo),"upper":str(hi),"worst":best[2],"safe":hi<F('4.09999')}
def main():
    print("A",A,maxima(A),flush=True)
    print("B",B,maxima(B),flush=True)
    for m in range(7,13):
        Bm=blend(m)
        result=maxima(Bm)
        print("m",m,"n",len(Bm),result,flush=True)
        (Path(__file__).parent/f'blend{m}.json').write_text(json.dumps({"bans":Bm,**result},indent=2)+"\n")
if __name__=='__main__': main()
