"""Cover the norm ball of radius 3/20 outside the two possible cones."""
import json
from corner import Q,inner,PEAKS

S=1<<25
U=Q*Q
D=U*S
P=3
H=20


def form(x,y):
    # w = u+t-v/4, in units of 1/D.  t,v,r are in units of 1/S.
    base=(y-x)*Q*S
    a=(Q-x-y)*Q
    b=x*y-U//4
    return base,a,b,abs(a)+abs(b)


def bound(f,t,v,r):
    z,a,b,c=f
    return z+t*a+v*b+r*c


def check(name,cone=True):
    cells=inner(name)
    cuts={}
    for a,b,w in cells:
        for c,d,u in cells:
            assert a+2<b-2 and c+2<d-2
            cuts[w,u]=form(b-2,c+2),form(a+2,d-2)
    assert len(cuts)==784
    f,g,j=(cuts[x,y][int(p<0)] for x,y,p in PEAKS)
    seq=list(cuts.values())
    stats=dict(nodes=0,empty=0,ordinary=0,linked=0,depth=0)
    def recurse(t,v,r,k):
        stats["nodes"]+=1
        stats["depth"]=max(stats["depth"],k)
        t0=max(0,abs(t)-r)
        v0=max(0,abs(v)-r)
        # u^2 <= E/(D H)^2.  The w-coordinate is nonnegative by symmetry.
        E=((P*S)**2-(2*t0*t0+v0*v0)*H*H)*U**2
        F=(t+r)*U-(v-r)*(U//4)
        def done(w):
            return w>=F and ((w-F)*H)**2>E
        if E<0 or done(0):
            stats["empty"]+=1
            return
        intervals=[]
        for (x,a,b,c),(y,h,i,l) in seq:
            hi=y+t*h+v*i-r*l
            if hi>=0:
                lo=x+t*a+v*b+r*c
                if lo<=hi:
                    intervals.append((lo,hi,False))
        lo=max(bound(f,t,v,r),bound(j,t,v,r))
        hi=bound(g,t,v,-r)
        if cone and lo<=hi and hi>=0:
            intervals.append((lo,hi,True))
        head=0
        used=False
        for lo,hi,link in sorted(intervals):
            if lo>head: break
            if hi>head:
                head=hi
                used|=link
                if done(head):
                    stats["linked" if used else "ordinary"]+=1
                    return
        assert r>1,(t,v,r,head)
        r//=2
        for a in (-r,r):
            for b in (-r,r):
                recurse(t+a,v+b,r,k+1)
    recurse(0,0,S//4,0)
    leaves=stats["empty"]+stats["ordinary"]+stats["linked"]
    assert 4*leaves==3*stats["nodes"]+1
    return stats


if __name__=="__main__":
    print(json.dumps({k:check(k) for k in ("cp35","nine")},indent=2))
