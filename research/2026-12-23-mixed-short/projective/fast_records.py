"""Audit exact integer rectangle records and accelerate reachable replay."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from certify import Graph,Table,prove,ev,Poly
import sys,time,json
from collections import deque
def dec(T,u):
    u,z=divmod(u,T.Z);u,q=divmod(u,T.Q);u,a=divmod(u,T.K)
    u,s=divmod(u,2);i,j=divmod(u,T.N)
    return i,j,s,a,q,z
def read(T,path):
    R={};bad=set()
    for line in Path(path).read_text().splitlines():
        a=list(map(int,line.split()));u,k=a[:2];key=dec(T,u)
        assert 0<=u<len(T.data) and T.data[u] and key not in R and key not in bad
        b=T.bounds(*key[3:]);assert max(map(abs,b[0]))<min(b[1][0],1-b[1][1]) and max(map(abs,b[2]))<1
        if k<0:
            assert a==[u,-1];bad.add(key);continue
        i,j,s,al,ah,ql,qh,zl,zh=a[2:]
        assert 0<=al<=ah<T.K and 0<=ql<=qh<T.Q and 0<=zl<=zh<T.Z
        vs=(i,j,s,al,ah,ql,qh,zl,zh)
        dep=set(product((i,),(j,),(s,),range(al,ah+1),range(ql,qh+1),range(zl,zh+1)))
        assert all(T.data[T.idx(*v)] for v in dep)
        R[key]=vs
    assert len(R)+len(bad)==sum(T.data)
    return R,bad
def deps(r):
    i,j,s,a,b,c,d,e,f=r
    return product((i,),(j,),(s,),range(a,b+1),range(c,d+1),range(e,f+1))
def check(G,T,key,r):
    i,j,s,a,q,z=key
    p=Poly.box(T.bounds(a,q,z));sign=-1 if r[2] else 1
    cuts=T.cuts();target=((cuts[0][r[3]],cuts[0][r[4]+1]),(cuts[1][r[5]],cuts[1][r[6]+1]),(cuts[2][r[7]],cuts[2][r[8]+1]))
    for n,l,r0,H in G.moves(i,j,T.depth,s):
        if (l,r0)!=(r[0],r[1]):continue
        A,B,C,D=H
        for e in (1,-1):
            vals=[]
            for x in p.vertices:
                a,b,c,d=(e*ev(h,x) for h in H)
                if b<=0 or sign*c<=0:break
                L=b+sign*c;vals.append((a/L,sign*c/L,(d+sign*a)/L))
            if len(vals)==len(p.vertices) and all(lo<=v<=hi for vs,(lo,hi) in zip(zip(*vals),target) for v in vs):
                return True
    return False
def main():
    G=Graph(sys.argv[1]);T=Table(sys.argv[2],G)
    records,bad=read(T,sys.argv[3]);print('positive rectangles',len(records),'need polyhedra',len(bad),flush=True)
    # Independently audit a deterministic sample of integer rectangle proofs.
    keys=sorted(records)
    for k in [keys[i*len(keys)//40] for i in range(40)]:
        assert check(G,T,k,records[k])
    print('40 rectangular records independently replayed',flush=True)
    if len(sys.argv)<5:return
    root=tuple(map(int,sys.argv[4].split(':')))
    out=Path(sys.argv[5]);seconds=int(sys.argv[6]);start=time.monotonic()
    Q=deque([root]);seen={root};done=set();rect=poly=0
    checkpoint=out.with_suffix('.checkpoint.json')
    # Bind exact inputs on resume.
    import hashlib
    hashes=[hashlib.sha256(Path(x).read_bytes()).hexdigest() for x in sys.argv[1:4]]
    if checkpoint.exists():
        data=json.load(open(checkpoint));assert data['hashes']==hashes and tuple(data['root'])==root
        Q=deque(map(tuple,data['queue']));seen=set(map(tuple,data['seen']));done=set(map(tuple,data['done']))
        rect,poly=data['rect'],data['poly']
    def save():
        checkpoint.write_text(json.dumps(dict(root=root,hashes=hashes,queue=list(Q),seen=sorted(seen),done=sorted(done),rect=rect,poly=poly)))
    while Q:
        if time.monotonic()-start>seconds:
            save();print('budget',len(done),rect,poly,len(Q));return
        k=Q.popleft()
        if k in records:
            dep=set(deps(records[k]));rect+=1
        else:
            dep=set();w={};res=prove(G,T,k,collect=dep,witness=w);poly+=1
            if not res[0]:
                Q.appendleft(k);print('failed',k,res,w,flush=True);save();return
        done.add(k)
        for v in dep:
            if v not in seen:seen.add(v);Q.append(v)
        if len(done)%1000==0 or k not in records and poly%50==0:
            save();print('done',len(done),'rect',rect,'poly',poly,'queued',len(Q),'elapsed',round(time.monotonic()-start,3),flush=True)
    out.write_text(json.dumps(dict(root=root,checked=len(done),rows=sorted(done),rect=rect,poly=poly),indent=2))
    print('closed exact reachable table',len(done),rect,poly,round(time.monotonic()-start,3))
if __name__=='__main__':main()
