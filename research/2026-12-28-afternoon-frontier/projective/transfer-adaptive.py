"""Exact inherited projective chart transfer to a shorter refined SFT.
Candidate trimming is local proof, not a global theorem unless no deletions,
and every actual root/height/infinite argument independently checked.
"""
import sys,json,time,hashlib,copy,os
from pathlib import Path
from collections import Counter
from multiprocessing import Pool
from fractions import Fraction as F
from functools import lru_cache
sys.path.insert(0,os.environ.get('BERSTEIN_PROJECTIVE_DIR',str(Path(__file__).resolve().parents[2]/'2026-12-28-projective')))
import cover,roots
from screen import BASE,chart,legal
from cover import Table, Offer,point,height,forms,orient,lc,raw
BASE_TABLE=Table()
from adapt import Adaptive
class Mapped(Table,Adaptive):
    def __init__(self,bans,extra=False):
        b=tuple(bans)
        labels,edges,live,_,_=chart(b)
        labels=[w for i,w in enumerate(labels) if i in live]
        idmap={w:i for i,w in enumerate(labels)}
        self.bans=list(b);self.labels=labels;self.n=len(labels)
        def state0(w):
            if not legal(w,b):return -1
            old=[p for p in labels if w.endswith(p)]
            return idmap[max(old,key=len)] if old else -1
        self.edges=[[state0(w+d) for d in '123'] for w in labels]
        self.mapping=[BASE_TABLE.state(w) for w in labels]
        self.charts=[BASE_TABLE.charts[i] for i in self.mapping];self.rho=[BASE_TABLE.rho[i] for i in self.mapping]
        self.unit=BASE_TABLE.unit;self.grid=BASE_TABLE.grid;self.depth=BASE_TABLE.depth;self.width=BASE_TABLE.width;self.cuts=BASE_TABLE.cuts
        assert min(self.mapping)>=0 and all(any(d>=0 for d in r) for r in self.edges)
        for i,row in enumerate(self.edges):
            for d,j in enumerate(row):
                if j>=0:assert BASE_TABLE.edges[self.mapping[i]][d]==self.mapping[j]
        # literal comparison through longest proper prefix, including every live suffix.
        m=max(map(len,b))
        for k in range(1,m):
            for w in cover.words(k):
                i=state0(w)
                if i>=0:assert self.edges[i]==[state0(w+d) for d in '123']
        self.rows=[];self.hints=[];self.extra=[];self.stats=Counter()
        for row in range(self.n*self.n*2*self.width):
            i,j,sg,k=self.decode(row)
            old=BASE_TABLE.address(self.mapping[i],self.mapping[j],sg,k)
            self.rows.append(BASE_TABLE.rows[old][:])
            def ok(w,i):
                for d in w:
                    i=self.edges[i][int(d)-1]
                    if i<0:return False
                return True
            hints=[(u,v)for u,v in BASE_TABLE.hints[old] if ok(u,i) and ok(v,j)]
            extra_hints={}
            for t in sorted(range(self.width),key=lambda t:abs(t-k)):
                for u,v in BASE_TABLE.hints[BASE_TABLE.address(self.mapping[i],self.mapping[j],sg,t)]:
                    if (u,v) not in hints and ok(u,i) and ok(v,j):extra_hints[u,v]=None
            self.hints.append(hints);self.extra.append(list(extra_hints) if extra else [])
    def state(self,w):
        assert w and set(w)<={'1','2','3'}
        if not legal(w,self.bans):return -1
        m=[i for i,v in enumerate(self.labels) if w.endswith(v)]
        return max(m,key=lambda i:len(self.labels[i])) if m else -1
    def parent0(self,i,j,k,a,b):
        s,d=self.unit,self.grid
        vs=[]
        for side in (0,1):
            q=self.cuts[k+side];p=s-q
            r=p*self.rho[j]+q*self.rho[i]
            for turn,g in enumerate((-r,r)):
                for end,t in enumerate((a,b)):
                    x=2*t-d;y=2*d
                    z=(p+q)*s*x*y+g*x*x
                    vs.append(point((p*s*y*y,q*s*y*y,g*y*y,z),(1<<side)|(4<<turn)|(16<<end)))
        return vs
    @lru_cache(maxsize=100000)
    def transformation(self,i,j,sg,left,right):
        a,r = self.branch(i,left);b,t=self.branch(j,right)
        u=(-1)**len(left);flip=sg^((len(left)+len(right))%2)
        return r,t,flip,forms(a,orient(b,(-1)**sg,(-1)**flip),u)
    def cover_query(self,row,bands,pad=False,extra=False):
        i,j,sg,k=self.decode(row)
        parent=self.parent if pad else self.parent0
        todo=[parent(i,j,k,a,b) for a,b in bands]
        tried=0;used=[]
        for u,v in self.hints[row]+(self.extra[row] if extra else []):
            if not todo:break
            r,t,f,coeff=self.transformation(i,j,sg,u,v)
            offer=Offer(self,r,t,f,coeff)
            before=self.stats['uses']
            todo=offer.subtract(todo);tried+=1
            if self.stats['uses']>before:used.append((u,v))
            # Conservative abort, and never call it a covered cell.
            if len(todo)>2500:return todo,used,tried,True
        return todo,used,tried,False
G=None;PAD=False;EXTRA=False;ADAPT=False
def work(row):
    t=G
    bands=t.rows[row]
    if not bands:return row,[],[],0,0,0
    todo,used,tried,cap=t.cover_query(row,bands,PAD,EXTRA)
    if todo and ADAPT and not cap:todo,used,tried=t.repair_new(row,todo,used,EXTRA,tried)
    if not todo:return row,bands,used,tried,0,0
    keep=[]
    # The original parent band is the union of its closed grid atoms.
    # Every retained atom disjoint from *all* residual polyhedra is already
    # covered by the union of used moves. The sign of t-z/g on a convex
    # polytope is decided by its vertex signs; exact height inequalities
    # are linear in the projective coefficients. If in doubt, recheck.
    tested=0; lost=set()
    d=t.grid
    def sign_range(poly,z):
        a=2*z-d;b=2*d
        v=[b*b*Z-a*b*(P+Q)-a*a*G for P,Q,G,Z,_ in poly]
        return min(v),max(v)
    for poly in todo:
        # conservative closed t intersection
        lo,hi=0,d
        while lo+1<hi:
            m=(lo+hi)//2
            if sign_range(poly,m)[0]>0:lo=m
            else:hi=m
        start=lo
        lo,hi=0,d
        while lo+1<hi:
            m=(lo+hi)//2
            if sign_range(poly,m)[1]<0:hi=m
            else:lo=m
        stop=hi
        lost.update(range(max(0,start-1),min(d,stop+1)))
    for a,b in bands:
        for z in range(a,b):
            if not PAD and z not in lost:
                keep.append((z,z+1));continue
            todo1,used1,n1,cap1=t.cover_query(row,[(z,z+1)],PAD,EXTRA);tried+=n1;tested+=1
            if not todo1:keep.append((z,z+1));used+=used1
    merged=[]
    for a,b in keep:
        if merged and merged[-1][1]==a:merged[-1]=(merged[-1][0],b)
        else:merged.append((a,b))
    return row,merged,list(dict.fromkeys(used)),tried,tested,int(cap)
def checkpoint(t,stem):
    data=''.join(' '.join(str(x)for p in bands for x in p)+' | '+' '.join('/'.join(w)for w in hints)+'\n'for bands,hints in zip(t.rows,t.hints))
    Path(stem+'.txt').write_text(data)
    cfg=dict(bans=t.bans,unit=t.unit,grid=t.grid,length=t.depth,labels=t.labels,edges=t.edges,charts=t.charts,radii=t.rho,cuts=t.cuts[:t.width+1],mapping=t.mapping)
    Path(stem+'.json').write_text(json.dumps(cfg,indent=2)+'\n')
    return hashlib.sha256(data.encode()).hexdigest()
def loadmask(t,path):
    lines=Path(path).read_text().splitlines();assert len(lines)==len(t.rows)
    for r,line in enumerate(lines):
        left,right=line.split('|');v=tuple(map(int,left.split()));assert len(v)%2==0
        row=list(zip(v[::2],v[1::2]));assert all(0<a<b<t.grid for a,b in row)
        assert all(row[j][1]<row[j+1][0] for j in range(len(row)-1))
        t.rows[r]=row
        # retain old full legal menus and saved winning suggestions.
        t.hints[r]=list(dict.fromkeys([tuple(w.split('/'))for w in right.split()]+t.hints[r]))
def run():
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('--bans',nargs='+',required=True)
    p.add_argument('--rounds',type=int,default=4)
    p.add_argument('--workers',type=int,default=2)
    p.add_argument('--prefix',required=True)
    p.add_argument('--extra',action='store_true')
    p.add_argument('--pad',action='store_true')
    p.add_argument('--resume')
    p.add_argument('--recentre',type=int,default=0,choices=(0,1,2))
    p.add_argument('--full',action='store_true')
    p.add_argument('--adapt',action='store_true')
    a=p.parse_args()
    global G,PAD,EXTRA,ADAPT
    ADAPT=a.adapt
    G=Mapped(BASE+tuple(a.bans),a.extra);PAD=a.pad;EXTRA=a.extra
    if a.recentre:
        import recenter
        Path(a.prefix+'-chart-audit.json').write_text(json.dumps(recenter.modify(G,a.recentre),indent=2)+'\n')
    if a.full:G.rows=[[(1,G.grid-1)]for _ in G.rows]
    if a.resume:loadmask(G,a.resume)
    N=len(G.rows);old=sum(b-a for row in G.rows for a,b in row)
    print('states',G.n,'rows',N,'old atoms',old,'bans',G.bans,'hints',sum(map(len,G.hints)),'extras',sum(map(len,G.extra)),flush=True)
    checkpoint(G,a.prefix+'-initial')
    start=time.monotonic()
    for k in range(1,a.rounds+1):
        ids=[i for i in range(N) if G.rows[i]]
        out=[[]for _ in range(N)];changes=tried=tested=caps=0
        moves=[[] for _ in range(N)]
        with Pool(a.workers) as pool:
            for idx,(row,retained,used,n,s,cap) in enumerate(pool.imap_unordered(work,ids,8)):
                out[row]=retained;moves[row]=used
                changes+=retained!=G.rows[row];tried+=n;tested+=s;caps+=cap
                if idx%250==0:print('round',k,'checked',idx+1,'/',len(ids),'changed',changes,'seconds',round(time.monotonic()-start,2),flush=True)
        n=sum(b-a for row in out for a,b in row);assert n<=old
        G.rows=out
        # Keep all original legal hints for next pass, put successful ones first.
        for i in ids:G.hints[i]=list(dict.fromkeys(moves[i]+G.hints[i]))
        digest=checkpoint(G,a.prefix+f'-r{k}')
        print('ROUND',json.dumps(dict(round=k,rows=len(ids),changed=changes,atoms=n,removed=old-n,nonempty=sum(bool(x)for x in out),tried=tried,split_tests=tested,caps=caps,digest=digest,seconds=time.monotonic()-start)),flush=True)
        if n==0 or n==old:break
        old=n
if __name__=='__main__':run()
