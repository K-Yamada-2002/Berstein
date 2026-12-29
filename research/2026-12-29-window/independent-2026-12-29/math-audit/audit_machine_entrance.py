from fractions import Fraction as F
from collections import defaultdict,deque
from pathlib import Path
from hashlib import sha256
import json
import audit_literal as lit
P=Path(__file__).resolve().parent
m=json.load(open(P/'machine-input.json'));adj=m['edges'];rules=m['rules']
assert len(adj)==34 and len(rules)==29
# Ordinary Hazel language comparison, not merely graph count.
def base_step(bans):
    prefixes=sorted({w[:i]for w in bans for i in range(len(w))},key=lambda w:(-len(w),w))
    def step(s,d):
        t=s+str(d)
        if any(t.endswith(w)for w in bans):return None
        return next(x for x in prefixes if t.endswith(x))
    def read(w):
        s=''
        for d in w:s=step(s,d);assert s is not None
        return s
    return step,read
step,read=base_step(lit.BASE)
def product(seeds,stepA,stepB):
    seen=set(seeds);todo=deque(seeds);cnt=0
    while todo:
        i,j=todo.popleft()
        for d in (1,2,3):
            v,w=stepA(i,d),stepB(j,d)
            assert (v is None)==(w is None),(i,j,d,v,w)
            if v is None:continue
            cnt+=1
            if (v,w)not in seen:seen.add((v,w));todo.append((v,w))
    return len(seen),cnt
def chart_step(i,d):
    j=adj[i][d-1];return j if j>=0 else None
baseprod=product([(i,read(w)) for i,w in enumerate(m['reps'])],chart_step,step)
# Independent state-aware monitor: maintain a set of pending (full pattern,
# consumed count), then canonically quotient by remaining suffix strings.
triggers=defaultdict(set)
for starts,pre,core,ends in rules:
    for i in starts:
        for e in ends.split(','):triggers[i].add(pre+core+e)
def monitor_step(state,d):
    i,p=state;j=chart_step(i,d)
    if j is None:return None
    tails=set()
    for w in p+tuple(triggers[i]):
        if w[0]!=str(d):continue
        if len(w)==1:return None
        tails.add(w[1:])
    return j,tuple(sorted(tails))
nodes=[(i,())for i in range(34)];enum={x:i for i,x in enumerate(nodes)};E=[]
for i,s in enumerate(nodes):
    for d in (1,2,3):
        j=monitor_step(s,d)
        if j is None:continue
        if j not in enum:enum[j]=len(nodes);nodes.append(j)
        E.append((i,d,enum[j]))
assert len(nodes)==143 and len(E)==349
sha=sha256(''.join(f'{i} {d} {j}\n'for i,d,j in E).encode()).hexdigest()
assert sha=='c7da7b188239c1abd4f1dfc5c2f4191374161faf209f292adc15b08d615cde44'
S={(i,d):j for i,d,j in E};T={(i,d):j for i,d,j in lit.E}
prod=product([(1,lit.roots[0]),(32,lit.roots[1])],lambda i,d:S.get((i,d)),lambda i,d:T.get((i,d)))
print("product",prod,file=__import__("sys").stderr)
reachable={1,32};todo=deque(reachable)
while todo:
    i=todo.popleft()
    for d in (1,2,3):
        j=S.get((i,d))
        if j is not None and j not in reachable:reachable.add(j);todo.append(j)
assert len(reachable)==133
back=defaultdict(list)
for i,d,j in E:back[j].append((d,i))
assert nodes[16]==(16,()) and S[16,2]==16
pads={16:''};todo=deque([16])
while todo:
    j=todo.popleft()
    for d,i in back[j]:
        if i not in pads:pads[i]=str(d)+pads[j];todo.append(i)
assert len(pads)==143 and max(map(len,pads.values()))==4
# Check startup stems and actual entrance physical bounds from independent
# literal Hazel extrema, not chart hull midpoint approximations.
def minmax_tail(w):
    s=read(w);results=[]
    for wantmin in (True,False):
        state=s;seq=''
        for k in range(200):
            d=(max if (k%2==0)==wantmin else min)(d for d in (1,2,3)if step(state,d)is not None)
            seq+=str(d);state=step(state,d)
        l,h=F(0),F(1)
        for d in map(int,reversed(seq)):l,h=1/(d+h),1/(d+l)
        results.append((l,h))
    return results
def image(w,x):
    a,b,c,d=lit.mat(w);v=[(a*t+b)/(c*t+d)for t in x];return min(v),max(v)
def side(w):
    lo,hi=minmax_tail(w);a,b,c,d=lit.mat(w)
    assert len(w)%2==0 and d==13
    return dict(word=w,shape=F(c,d),q=d,lo=image(w,lo),hi=image(w,hi))
u,v=side('111111'),side('1231')
assert [u['shape'],v['shape']]==[F(8,13),F(10,13)]
chart=(P/'chart').read_text().splitlines();N,W,D,T0,Q=map(int,chart[0].split());assert (N,W,D,T0)==(42,419,208,64)
assert sha256((P/'chart').read_bytes()).hexdigest()=='8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd'
cs=[list(map(int,r.split()))for r in chart[1:N+1]];cuts=[F(int(x),Q)for x in chart[N+1].split()]
row=62405;g,b=divmod(row,W);i,j=divmod(g//2,N)
assert (i,j,g%2,b-W)==(1,32,0,-26)
for x,k in [(u,i),(v,j)]:
    assert F(cs[k][3],Q)<=x['shape']<=F(cs[k][4],Q)
    lo,hi=minmax_tail(x['word']);a,b,c,d=map(lambda z:F(z,Q),cs[k][5:9]);assert a<=lo[0]<=lo[1]<=b<c<=hi[0]<=hi[1]<=d
def width(x):return x['hi'][0]-x['lo'][1],x['hi'][1]-x['lo'][0]
wu,wv=width(u),width(v);assert wu[0]>wv[1]>0
ratio=wv[0]/wu[1],wv[1]/wu[0];bi=row%W
assert cuts[bi*T0]<=ratio[0]<=ratio[1]<=cuts[(bi+1)*T0]
# The perturbation coefficient ratio [999/1000,1001/1000] is a proof allowance;
# the actual entrance is ratio c=1 and is strictly inside its cell.
l,h=22,199
L=3+F(D-l,D)*(u['lo'][1]+v['lo'][1])+F(l,D)*(u['hi'][1]+v['hi'][1])
H=3+F(D-h,D)*(u['lo'][0]+v['lo'][0])+F(h,D)*(u['hi'][0]+v['hi'][0])
claimed=tuple(map(F,lit.INPUT['entry'][0]['guaranteed']))
assert L<=claimed[0]<lit.BL<lit.BH<F('4.312')<claimed[1]<=H
# Read the actual frozen old mask, not only its saved entry.
mask=Path(__import__('sys').argv[1]);hash0=sha256()
with mask.open('rb')as f:
    found=None
    for k,line in enumerate(f):
        hash0.update(line)
        if k==row:found=list(map(int,line.split()))
assert hash0.hexdigest()=='97828b0f11b1209d6d0a7ffa5136442d3b136cfb56a0014da17242367651b3f0'
assert any(a<=l<h<=b for a,b in zip(found[::2],found[1::2]))
# No partial history cut or unresolved legacy flag at entrance.
repo=Path(__import__('sys').argv[2])/'research'
cut=(repo/'2026-12-28-run/holes.txt').read_text().splitlines()
pending=(repo/'2026-12-29-restart/pending.txt').read_text().splitlines()
assert not any(int(x.split()[0])==row for x in cut+pending)
def out(x):
    if isinstance(x,F):return str(x)
    if isinstance(x,dict):return {k:out(v)for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [out(v)for v in x]
    return x
result=dict(base_chart_product=dict(states=baseprod[0],edges=baseprod[1]),monitor_states=len(nodes),monitor_edges=len(E),graph_sha256=sha,root_reachable=len(reachable),literal_product=dict(states=prod[0],edges=prod[1]),padding=dict(states=len(pads),max_length=max(map(len,pads.values()))),entry=dict(row=row,states=[i,j],ratio_bin=bi-W,atom_run=[l,h],left=u,right=v,ratio=list(ratio),ratio_bounds=[cuts[bi*T0],cuts[(bi+1)*T0]],certified_span=[L,H],claimed_span=list(claimed),mask_row=found,mask_sha256=hash0.hexdigest(),cut_count=len(cut),pending_count=len(pending)))
print(json.dumps(out(result),indent=2))
