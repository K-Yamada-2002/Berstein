"""Independent exact coverage of supported shape cells in a frozen product chart.
For a path of K appended digits, start with the entire prior shape interval.
For shorter paths from the physical roots, start with the exact entry shape.
A next-digit restriction appends no digit, so the ordinary state's paths suffice
if the restricted state is also checked on the actual path images.
"""
from fractions import Fraction as F
from pathlib import Path
import json,sys
Q=2**40
def step(r,d):
    a,b=r
    return 1/(d+b),1/(d+a)
def cf_shape(w):
    r=F(0)
    for d in w:r=1/(int(d)+r)
    return r,r
def main(chart,shape_mask,state_map):
    raw=list(map(int,Path(chart).read_text().split()))
    N,W,D,T,Q0=raw[:5];assert Q0==Q
    st=[raw[5+9*i:5+9*(i+1)]for i in range(N)]
    extra=raw[5+9*N+W*T+1:];assert len(extra)==N
    mp=json.loads(Path(state_map).read_text());n0=mp['ordinary'];assert N==len(mp['states'])
    m=Path(shape_mask).read_text().split();assert list(map(int,m[:2]))==[N,16];ms=m[2:]
    S=16;K=6
    box=[(F(s[3],Q),F(s[4],Q))for s in st]
    def cuts(i,t):return F(st[i][3]+(st[i][4]-st[i][3])*t//S,Q)
    def covered(i,r):
        a,b=r;assert box[i][0]<=a<=b<=box[i][1],('outside shape',i,r,box[i])
        # Covered by closed union of marked cells (zero-width exact points included).
        cursor=a
        for j,bit in enumerate(ms[i]):
            if bit=='0':continue
            assert bit=='1'
            l,h=cuts(i,j),cuts(i,j+1)
            if l<=cursor<=h:
                cursor=max(cursor,h)
                if cursor>=b:return True
        return False
    edge_count=0
    for i in range(N):
        for d,t in enumerate(st[i][:3],1):
            if t>=0:
                a,b=step(box[i],d);assert box[t][0]<=a<=b<=box[t][1]
                edge_count+=1
        t=extra[i]
        if t>=0:
            assert box[t][0]<=box[i][0] and box[i][1]<=box[t][1]
    def path(i,r,k):
        if k==0:
            assert covered(i,r),('unsupported',i,r)
            if extra[i]>=0:assert covered(extra[i],r),('unsupported restriction geometry',i,extra[i],r)
            return 1
        return sum(path(t,step(r,d),k-1) for d,t in enumerate(st[i][:3],1) if t>=0)
    count=sum(path(i,box[i],K)for i in range(N))
    rr=json.loads((Path(chart).parent/"root-bindings.json").read_text())[0]["row"]
    g=rr//W//2;i,j=divmod(g,N)
    # Both physical entry lengths are even. Their exact state is independently
    # obtained from literal words in the earlier product-root audit.
    assert rr//W%2==0
    early=sum(path(s,cf_shape(w),k)for s,w in ((i,'111111'),(j,'1231'))for k in range(K))
    print(json.dumps(dict(states=N,ordinary=n0,edges=edge_count,K=K,S=S,length_K_paths=count,early_entry_paths=early,root_states=[i,j]),indent=2))
if __name__=='__main__':main(*sys.argv[1:])
