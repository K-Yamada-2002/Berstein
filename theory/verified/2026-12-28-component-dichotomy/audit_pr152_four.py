#!/usr/bin/env python3
"""Independent exact quaternary cut, fan, pressure checks (PR #152)."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json
# Same proven invariant hull but independent matrix evaluations and powers.
J=F(1,5),F(5,6)
LIMIT=F('4.52173'); CUT=F('4.49'); Q=1<<49
DIG='1234'
BANS=('14','41','24','42','343','31313')
@lru_cache(None)
def mat(w):
    a,b,c,d=1,0,0,1
    for k in reversed(w):
        k=int(k)
        a,b,c,d=c,d,a+k*c,b+k*d
    assert a*d-b*c == (-1)**len(w)
    return a,b,c,d
@lru_cache(None)
def hull(w):
    a,b,c,d=mat(w)
    x,y=((a*t+b)/(c*t+d) for t in J)
    return min(x,y),max(x,y)
def h(w,i):
    a,b=hull(w[:i][::-1]);c,d=hull(w[i+1:]);e=int(w[i])
    return e+a+c,e+b+d
def legality(w):return all(z not in w for z in BANS)
def safety(w,prev=''):
    # Tail is exactly all 2s; 40 digits followed by free J is an outer bound.
    p=w+'2'*40
    r=F(0)
    for i,d in enumerate(w):
        a,b=hull(w[:i][::-1]+prev);c,e=hull(p[i+1:])
        r=max(r,int(d)+b+e)
    return max(r,F(2)+2*J[1])
def cap_and_cuts():
    hs=[]
    for d in DIG:
        a,b=hull(d);assert J[0]<=a<b<=J[1]
        hs.append((a,b))
    assert all(h2<l1 for (l1,h1),(l2,h2)in zip(hs,hs[1:]))
    necessary={w:str(max(h(w,i)[0]for i in range(len(w))))for w in BANS}
    assert all(F(a)>LIMIT for a in necessary.values())
    mixed=F(4)+hull('3')[0]+min(hull(w)[0]for w in ('3','43','44'))
    assert mixed>CUT
    # Nonadjacent cuts: 1/3,1/4 by 2∞; 2/4 by 32∞
    assert hull('3')[1]<hull('2')[0]<hull('2')[1]<hull('1')[0]
    assert hull('4')[1]<hull('2')[0]
    a,b=hull('3'+'2'*40)
    assert hull('4')[1]<a<=b<hull('2')[0]
    nonadj={k:str(safety(w,p)) for k,w,p in [('1/3 and 1/4','2',''),('2/4 prev3','3','3'),('2/4 prev4','3','4')]}
    assert all(F(v)<CUT for v in nonadj.values())
    # Side, opposite, force, direction of comparison of cut to tested side.
    rows=[('1133','2',('113',),True),('23111','1',('231',),False),('21312','3',('2131',),True),('331','2',('33','34'),False),('31312','4',('31312',),True)]
    results=[]
    for w,opp,force,less in rows:
        lo,hi=hull(w+'2'*40)
        if less:assert hull(opp)[1]<lo
        else:assert hi<hull(opp)[0]
        cap=max(safety(w,p)for p in ('3','4')if opp=='4') if opp=='4' else safety(w)
        assert cap<CUT
        n=len(force[0]);checked=0
        for rest in product(DIG,repeat=n-1):
            s=w[0]+''.join(rest)
            if not legality(s)or s in force:continue
            a,b=hull(s)
            assert hi<a if less else b<lo
            checked+=1
        results.append([w,checked,str(cap)])
    return dict(necessary=necessary,mixed=str(mixed),nonadjacent=nonadj,unit_cuts=results,cuts=sum(r[1]for r in results))
def upperpow(x,p,r):
    # exact rational upward rounding of x^(p/r), unit Q.
    T=x.numerator**p*Q**r;V=x.denominator**p
    lo,hi=0,Q
    while hi-lo>1:
        m=(hi+lo)//2
        if m**r*V>=T:hi=m
        else:lo=m
    assert lo**r*V<T<=hi**r*V
    return hi
def fans():
    out=[]
    for ws in (('113','231'),('2131','33'),('2131','34'),('2131','331312','344'),('31312','4')):
        # Q_new/Q_old = C*x+D; x≥1/5. F_w = (A*x+B)/(C*x+D)
        # Appended digits compose continuant denominator by transposed maps,
        # so previous ratio multiplier is B*x+D for outward-order word,
        # not C*x+D. Compute by transposition independently:
        # q matrix [[a,b],[c,d]], row (qprev,q) times it yields
        # new q = qprev*b+q*d.
        v=[]
        for w in ws:
            A,B,C,D=mat(w)
            v.append(upperpow(1/(B*F(1,5)+D),8,25))
        assert sum(v)<Q
        out.append([ws,sum(v)])
    return out
def pressure(bins=160,steps=90):
    # Outward upper weights at left endpoint, state last digit.
    nexts={d:[k for k in DIG if d+k not in BANS[:4]]for d in DIG}
    rows=[]
    for i in range(bins):
        lo,hi=F(i,bins),F(i+1,bins)
        row={}
        for k in DIG:
            a,b=1/(int(k)+hi),1/(int(k)+lo)
            # Verify the complete set of closed ratio bins by
            # literal intersection, not floor division formula.
            targets=[j for j in range(bins)if F(j,bins)<=b and F(j+1,bins)>=a]
            assert targets
            row[k]=(targets,upperpow(b,36,25))
        rows.append(row)
    v={d:[Q]*bins for d in DIG}
    for step in range(steps):
        u={d:[0]*bins for d in DIG}
        for i,row in enumerate(rows):
            scores={k:(c*max(v[k][j]for j in targets)+Q-1)//Q for k,(targets,c)in row.items()}
            for d in DIG:u[d][i]=sum(scores[k]for k in nexts[d])
        v=u
    hi=max(max(row)for row in v.values());assert hi<Q
    return dict(bins=bins,steps=steps,maximum_upper=hi,Q=Q)
if __name__=='__main__':
    print(json.dumps(dict(cut_audit=cap_and_cuts(),fans=fans(),scale=Q,pressure=pressure()),indent=2))
