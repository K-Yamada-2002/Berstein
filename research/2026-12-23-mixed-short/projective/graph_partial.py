"""Build invariant rational hulls with the two standard next-digit restrictions."""
from pathlib import Path
from fractions import Fraction as F
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from blend import A,B
from chart import quotient
from language import Language
Q=10**12

def one(bans):
    lg=Language([1,2,3],[tuple(map(int,w)) for w in bans])
    labels=quotient(lg);live=set(lg.states)
    while True:
        nxt={t for p in live for d in lg.digits if (t:=lg.step(p,d)) in live}
        if nxt==live:break
        live=nxt
    reps={}
    for w in sorted(live):reps.setdefault(labels[w],w)
    idx={v:i for i,v in enumerate(sorted(reps))}
    rep=[reps[v] for v in sorted(reps)]
    edges=[tuple(idx.get(labels.get(lg.step(w,d)),-1) for d in lg.digits) for w in rep]
    n0=len(edges);parts=[-1]*n0;sec=[-1]*n0
    lookup={}
    for i in range(n0):
        row=edges[i]
        if min(row)<0:continue
        for group,dst in [((2,3),parts),((1,2),sec)]:
            rr=tuple(t if d in group else -1 for d,t in enumerate(row,1))
            if rr not in lookup:
                lookup[rr]=len(edges);edges.append(rr);parts.append(-1);sec.append(-1)
            dst[i]=lookup[rr]
    n=len(edges)
    boxes=[(0,Q)]*n
    for _ in range(60):
        new=[]
        for ts in edges:
            children=[(Q*Q//(d*Q+boxes[t][1]),-(-Q*Q//(d*Q+boxes[t][0]))) for d,t in enumerate(ts,1) if t>=0]
            new.append((min(a for a,b in children),max(b for a,b in children)))
        assert all(a<=c<d<=b for (a,b),(c,d) in zip(boxes,new));boxes=new
    rows=[]
    for i,ts in enumerate(edges):
        lo,hi=boxes[i]
        for d,t in enumerate(ts,1):
            if t>=0:
                a,b=Q*Q//(d*Q+boxes[t][1]),-(-Q*Q//(d*Q+boxes[t][0]))
                assert lo<=a<b<=hi
        for t in (parts[i],sec[i]):
            if t>=0:
                assert parts[t]<0 and sec[t]<0
                assert all(a<0 or a==b for a,b in zip(edges[t],ts))
                assert lo<=boxes[t][0]<boxes[t][1]<=hi
        w=''.join(map(str,rep[i])) or '-' if i<len(rep) else '-'
        rows.append((ts,lo,hi,w,parts[i],sec[i]))
    hub=idx[labels[lg.scan([2]*20)]]
    return rows,hub
def main():
    name,out=sys.argv[1:]
    short13=json.loads((Path(__file__).parent.parent/'blend8.json').read_text())['bans']
    if name=='AB':
        a,h1=one(A);b,h2=one(B);off=len(a);shift=lambda t:t+off if t>=0 else -1
        rows=a+[(tuple(shift(t) for t in ts),l,h,w,shift(p),shift(s)) for ts,l,h,w,p,s in b];hub=(h1,h2+off)
    else:
        rows,h=one({'A':A,'B':B,'short13':short13,'mix1317':json.loads((Path(__file__).parent/'mix1317-bans.json').read_text()),'full':[],'petal':['1313','3131','21312']}[name]);off=0;hub=(h,h)
    with open(out,'w') as f:
        print(len(rows),Q,off,*hub,file=f)
        for ts,l,h,w,p,s in rows:print(*ts,l,h,w,p,s,file=f)
    print(name,len(rows),off,hub)
if __name__=='__main__':main()
