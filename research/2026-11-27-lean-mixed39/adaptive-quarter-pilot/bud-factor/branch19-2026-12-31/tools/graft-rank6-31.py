from pathlib import Path as P
from dataclasses import dataclass
from collections import defaultdict
import subprocess,sys,json
N,W,D=42,419,208
RIDS=[835341,1116484]
root=P('..')
adj=[list(map(int,l.split()))[:3] for l in (root/'rank127/state/chart').read_text().splitlines()[1:N+1]]
flagrows=defaultdict(list)
with P('full-flags.txt').open() as f:
    next(f)
    for l in f:
        id,z,side,s,o,w=l.split()
        flagrows[int(id)].append((int(z),int(side),int(s),int(o),'' if w=='-' else w))
bank={}
for l in P('protected-bank.txt').open():
    id,z,n,*ps=l.split();bank[int(id),int(z)]={(int(ps[2*i]),ps[2*i+1])for i in range(int(n))}
def walk(src,w):
    for d in w:src=adj[src][int(d)-1];assert src>=0
    return src
def safe(row,line):
    a=line.split();w,v=(x if x!='-' else '' for x in a[1:3])
    i,j,k0,k1,lo,hi=map(int,a[3:9]);g=row//W;sg=g%2;srcL,srcR=divmod(g//2,N)
    parity=(sg+len(w)+len(v))%2
    for k in range(k0,k1+1):
        sw=k>=0;ci,cj=(j,i)if sw else(i,j);ck=-1-k if sw else k
        id=((ci*N+cj)*2+parity+1)*W+ck
        flip=(len(w)%2)^(sw and parity);l,h=(D-hi,D-lo)if flip else(lo,hi)
        for z,b,s,o,m in flagrows[id]:
            if not l<=z<h:continue
            side=b^sw;src,word=(srcR,v)if side else(srcL,w)
            fires=s==0 or (s<len(word) and word[-s:]==m[:s] and walk(src,word[:-s])==o)
            if fires and (not m or (b,m[s:]) not in bank.get((id,z),())):return False
    return True
def erase(need,l,h):
    if l>=h:return need
    res=[]
    for a,b in need:
        if h<=a or l>=b:res.append((a,b));continue
        if a<l:res.append((a,l))
        if h<b:res.append((h,b))
    return res
@dataclass
class Node:
    geom:list
    need:list
    donors:list
    kids:list
def parse(lines,idx=0):
    a=lines[idx].split();assert a[0]=='B' and len(a)>=12 and (len(a)-10)%2==0
    geom=list(map(int,a[1:10]));need=list(zip(map(int,a[10::2]),map(int,a[11::2])))
    idx+=1;donors=[]
    while lines[idx].startswith('D '):donors.append(lines[idx]);idx+=1
    t=lines[idx].strip();idx+=1;kids=[]
    if t=='S':
        for _ in range(2):
            child,idx=parse(lines,idx);kids.append(child)
    else:assert t=='E'
    return Node(geom,need,donors,kids),idx
def get_trace(rid):
    fs=[p for p in P('r6safe').glob('*.repair.ids') if str(rid) in p.read_text().splitlines()]
    assert len(fs)==1
    p=P(fs[0].name.removesuffix('.repair.ids')+'.trace.zst')
    out=[];found=False
    with subprocess.Popen(['zstd','-dc',str(p)],stdout=subprocess.PIPE,text=True) as proc:
        for l in proc.stdout:
            if l.startswith('R '):
                found=int(l.split()[1])==rid
            elif found:out.append(l.strip())
        assert proc.wait()==0
    assert out
    node,end=parse(out);assert end==len(out);return node
def render(rid,node,need,scale,ratioFactor,requests,resolved,stats):
    geom=node.geom.copy()
    for i in range(3,7):geom[i]*=scale
    for i in range(7,9):geom[i]*=ratioFactor
    safe_ds=[]
    for d in node.donors:
        if safe(rid,d):safe_ds.append(d)
        else:stats['dropped']+=1
    incoming=need
    for d in safe_ds:
        l,h=map(int,d.split()[-2:]);need=erase(need,l,h)
    line='B '+' '.join(map(str,geom+[i for a,b in incoming for i in (a,b)]))
    if not need:return [line,*safe_ds,'E']
    if node.kids:
        return [line,*safe_ds,'S',*render(rid,node.kids[0],need,scale,ratioFactor,requests,resolved,stats),*render(rid,node.kids[1],need,scale,ratioFactor,requests,resolved,stats)]
    key=len(requests);requests.append((key,rid,*geom[3:],len(need),*[i for a,b in need for i in (a,b)]))
    stats['grafts']+=1
    if key not in resolved:return [line,*safe_ds,'UNRESOLVED '+str(key)]
    p=resolved[key]
    rr,end=parse(p);assert end==len(p) and rr.geom==geom and rr.need==need
    return [line,*safe_ds,*p[1:]]
def main():
    S=int(sys.argv[1]);mode=sys.argv[2];assert S%16==0
    ratioFactor=int(sys.argv[3]) if len(sys.argv)>3 else 1
    base=P('graft-r6-'+str(S) if ratioFactor==1 else f'graft-r6-T{64*ratioFactor}-S{S}')
    resolved={}
    if mode=='finish':
        for l in P(str(base)+'.local.trace').read_text().splitlines():
            if l.startswith('G '):key=int(l.split()[1]);resolved[key]=[]
            else:resolved[key].append(l)
    requests=[];stats={'dropped':0,'grafts':0};trees={}
    for rid in RIDS:
        node=get_trace(rid)
        trees[rid]=render(rid,node,node.need,S//16,ratioFactor,requests,resolved,stats)
    P(str(base)+'.requests').write_text(''.join(' '.join(map(str,r))+'\n' for r in requests))
    print(stats, 'per row', { rid:sum(r[1]==rid for r in requests) for rid in RIDS})
    if mode=='finish':
        accepted=[rid for rid,t in trees.items()if not any(l.startswith('UNRESOLVED ')for l in t)]
        P(str(base)+'.success.ids').write_text(''.join(f'{i}\n'for i in accepted))
        P(str(base)+'.trace').write_text(''.join(f'R {rid}\n'+'\n'.join(trees[rid])+'\n'for rid in accepted))
        print('grafted rows',accepted,'local accepted',len(resolved),'/',len(requests))
if __name__=="__main__":main()
