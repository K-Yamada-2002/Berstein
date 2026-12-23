"""Rational normalizing hulls, with no remembered shape variable."""
from pathlib import Path
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from blend import A,B
from chart import quotient
from language import Language,cf_outer
import json
Q=10**12

def one(bans):
    lg=Language([1,2,3],[tuple(map(int,w)) for w in bans])
    labels=quotient(lg)
    live=set(lg.states)
    while True:
        nxt={t for p in live for d in lg.digits if (t:=lg.step(p,d)) in live}
        if nxt==live:break
        live=nxt
    reps={}
    for x in sorted(live):reps.setdefault(labels[x],x)
    states=sorted(reps)
    idx={v:i for i,v in enumerate(states)}
    rep=[reps[v] for v in states]
    rows=[]
    for p in rep:
        nexts=[idx.get(labels.get(lg.step(p,d)),-1) for d in lg.digits]
        assert all(t>=0 or lg.step(p,d) is None for d,t in zip(lg.digits,nexts))
        a=cf_outer(lg.extremal_tail(p,True).digits(60))[0]
        b=cf_outer(lg.extremal_tail(p,False).digits(60))[1]
        rows.append((nexts,(a*Q).__floor__(),(b*Q).__ceil__(),''.join(map(str,p)) or '-'))
    shapes=[(0,Q)]*len(rows)
    for _ in range(24):
        new=[(Q,0)]*len(rows)
        for i,(ts,l,h,w) in enumerate(rows):
            a,b=shapes[i]
            for d,t in enumerate(ts,1):
                if t>=0:
                    x,y=Q*Q//(d*Q+b),-(-Q*Q//(d*Q+a))
                    c,e=new[t];new[t]=(min(c,x),max(e,y))
        shapes=new
    for i,(ts,l,h,w) in enumerate(rows):
        a,b=shapes[i]
        for d,t in enumerate(ts,1):
            if t>=0:
                x,y=Q*Q//(d*Q+b),-(-Q*Q//(d*Q+a))
                assert shapes[t][0]<=x<y<=shapes[t][1]
    rows=[(ts,l,h,w,a,b) for (ts,l,h,w),(a,b) in zip(rows,shapes)]
    # Use invariant outward rational hulls, not rounded individual extrema
    # (the latter can miss another rounded child endpoint by one unit).
    boxes=[(0,Q)]*len(rows)
    for _ in range(60):
        new=[]
        for ts,l,h,w,*rest in rows:
            children=[(Q*Q//(d*Q+boxes[t][1]),-(-Q*Q//(d*Q+boxes[t][0]))) for d,t in enumerate(ts,1) if t>=0]
            new.append((min(a for a,b in children),max(b for a,b in children)))
        assert all(a<=c<d<=b for (a,b),(c,d) in zip(boxes,new))
        boxes=new
    for i,(ts,*_) in enumerate(rows):
        a,b=boxes[i]
        for d,t in enumerate(ts,1):
            if t>=0:
                c,e=Q*Q//(d*Q+boxes[t][1]),-(-Q*Q//(d*Q+boxes[t][0]))
                assert a<=c<e<=b
    rows=[(ts,a,b,w,*rest) for (ts,l,h,w,*rest),(a,b) in zip(rows,boxes)]
    hub=idx[labels[lg.scan([2]*20)]]
    return rows,hub

def main():
    name,out=sys.argv[1:]
    short13=json.loads((Path(__file__).parent.parent/'blend8.json').read_text())['bans']
    if name=='AB':
        a,h1=one(A);b,h2=one(B);off=len(a)
        rows=a+[(tuple(t+off if t>=0 else -1 for t in ts),l,h,w,rl,rh) for ts,l,h,w,rl,rh in b]
        hub=(h1,h2+off)
    else:
        rows,h=one({'A':A,'B':B,'short13':short13,'full':[],'petal':['1313','3131','21312']}[name]);off=0;hub=(h,h)
    with open(out,'w') as f:
        print(len(rows),Q,off,*hub,file=f)
        for ts,l,h,w,rl,rh in rows: print(*ts,l,h,rl,rh,w,file=f)
    print(name,len(rows),off,hub)
if __name__=='__main__':main()
