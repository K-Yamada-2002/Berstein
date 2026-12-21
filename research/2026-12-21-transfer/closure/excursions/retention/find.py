from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from escape import A,B,E,Q,Node,advance,union,recover,free_moves,state,STATES

scale=10**12

def prepare(fixed=3):
    o=Node()
    layers=[{(o,o):[(A-E,B+E)]}]
    parents=[]
    for _ in range(3):
        parents.append({})
        rows,n=advance(layers[-1],parents=parents[-1])
        layers.append(rows)
    rows,n=advance(rows)
    outer=union((a-E,b+E) for p in rows.values() for a,b in p)
    gaps=[(b,c) for (a,b),(c,d) in zip(outer,outer[1:])]
    assert len(gaps)==284
    opts=[]
    for l,h in gaps:
        choices=[]
        for (x,y),pieces in layers[fixed].items():
            if all(max(l,u+E)>=min(h,v-E) for u,v in pieces):
                continue
            for a,b,path in recover(l,h,x,y,parents[:fixed],[(x.word,y.word)]):
                choices.append((a,b,x,y,path))
        opts.append(sorted(choices,key=lambda t:t[0]-t[1]))
    return gaps,opts

def window(x,y,half):
    w=(x.w+y.w)
    return tuple(((x.a+y.a)*scale+(scale//2+u)*w)//(2*scale) for u in (-half,half))

def search(x,y,l,h,half,budget,d,seen):
    if d==0 or budget[0]<=0:return
    budget[0]-=1
    prospects=[]
    for a,b in free_moves(x,y,l,h):
        key=(a,b,l,h)
        if key in seen:continue
        seen.add(key)
        u,v=window(a,b,half)
        if u>=v-2*E or u>=h-E or v<=l+E:continue
        if u>l+E and v<h-E and state(a) in STATES and state(b) in STATES:
            return [(a.word,b.word)]
        lo=max(u+E,l)
        hi=min(v-E,h)
        if hi<=lo:continue
        prospects.append((lo,hi,a,b,(hi-lo)/(v-u)))
    for lo,hi,a,b,_ in sorted(prospects,key=lambda t:-t[-1]):
        z=search(a,b,lo,hi,half,budget,d-1,seen)
        if z is not None:return [(a.word,b.word)]+z

def solution(choices,half,effort=30):
    for a,b,x,y,path in choices:
        extra=search(x,y,a,b,half,[effort],12,set())
        if extra:return path+extra
    return []

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    tight="tight" in sys.argv[1:]
    early=tight or "early" in sys.argv[1:]
    gaps,options=prepare(2 if early else 3)
    if "local" in sys.argv[1:]:
        l,h=485843767065*10**56,485843767098*10**56
        local=[(max(a,l),min(b,h),x,y,path)
               for a,b,x,y,path in options[260] if min(h,b)>max(a,l)]
        options=[local]
    else:
        local=None
    half=60000000000 if early else (257135320000 if local else 150274244050)
    if tight:
        half=53791442600 if local else 42652310000
    for item in options:
        path=solution(item,half,80 if tight else (40 if local else 20))
        assert path
        print(" ".join(u+"/"+v for u,v in path))
