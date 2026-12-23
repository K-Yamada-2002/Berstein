"""Exact finite invariant outer domains for physically reachable CF shapes."""
from pathlib import Path
from fractions import Fraction as F
from bisect import bisect_right
from collections import deque
import json,sys,hashlib
sys.path.insert(0,'research/2026-12-20-width')
from chart import Chart,UNIT,cf_matrix,digits

def merge(parts):
 out=[]
 for a,b in sorted(set(parts)):
    assert 0<=a<=b<=1
    if out and a<=out[-1][1]:out[-1]=(out[-1][0],max(b,out[-1][1]))
    else:out.append((a,b))
 return out

def image(x,d):
 a,b=x
 return 1/(d+b),1/(d+a)

def inside(domain,a,b):
 # domain merged & sorted
 i=bisect_right(domain,(a,F(2)))-1
 return i>=0 and domain[i][0]<=a<=b<=domain[i][1]

def generate(c,K,S):
 n=len(c.reps)
 assert all(t< n for row in c.edges[:n] for t in row)
 edges=c.edges[:n]
 # All length-K backwards paths in the ordinary live graph.
 outer=[[(F(0),F(1))] for _ in range(n)]
 for _ in range(K):
    nxt=[[] for _ in range(n)]
    for i,row in enumerate(edges):
      for d,j in enumerate(row,1):
        if j>=0:nxt[j].extend(image(x,d)for x in outer[i])
    outer=[merge(x)for x in nxt]
 # Enumerate prefixes until first live state. A repeated nonlive context
 # would be a cycle, so stop with an error rather than omit that case.
 entry=[set()for _ in range(n)]
 todo=deque([((),F(0),frozenset())]);term=0;entry_words=[]
 while todo:
    w,r,seen=todo.popleft();key=c.key(w)
    if key is None:continue
    if key in c.index:
      i=c.index[key];entry[i].add(r);term+=1
      entry_words.append((''.join(map(str,w)),i,str(r)))
      continue
    assert key not in seen,("nonlive cycle",w,key)
    for d in (1,2,3):todo.append((w+(d,),1/(d+r),seen|{key}))
    assert len(todo)<100000
 assert term
 # Physical shapes with fewer than K transitions since entry.
 finite=[set(x)for x in entry];front=entry
 for _ in range(K-1):
   nxt=[set()for _ in range(n)]
   for i,row in enumerate(edges):
    for d,j in enumerate(row,1):
     if j>=0:nxt[j].update(1/(d+r)for r in front[i])
   for i in range(n):finite[i].update(nxt[i])
   front=nxt
 ordinary=[]
 for i in range(n):
    l,h=map(lambda x:F(x,UNIT),c.shapes[i])
    parts=list(outer[i])+[(r,r)for r in finite[i]]
    ordinary.append(merge((max(a,l),min(b,h))for a,b in parts if max(a,l)<=min(b,h)))
 assert all(ordinary)
 # Auxiliary two-choice states receive the union of all sources.
 full=ordinary+[[]for _ in range(c.n-n)]
 for i in range(n):
   for j in (c.partial[i],getattr(c,'second',[-1]*c.n)[i]):
    if j>=0:full[j].extend(ordinary[i])
 full=[merge(x)for x in full]
 assert all(full)
 # Direct exact independent invariance check of every interval on every
 # ordinary digit and zero-digit restriction edge.
 checks=0
 for i,row in enumerate(c.edges):
   l,h=map(lambda x:F(x,UNIT),c.shapes[i])
   for a,b in full[i]:assert l<=a<=b<=h
   for d,j in enumerate(row,1):
     if j>=0:
       for x in full[i]:
         a,b=image(x,d)
         assert inside(full[j],a,b),(i,j,d,x,a,b)
         checks+=1
   for j in (c.partial[i],getattr(c,'second',[-1]*c.n)[i]):
     if j>=0:
       for a,b in full[i]:
         assert inside(full[j],a,b)
         checks+=1
 # Recheck entry shape exactly if inside the old chart's invariant hull.
 for w,i,rs in entry_words:
   r=F(rs);l,h=map(lambda x:F(x,UNIT),c.shapes[i])
   if l<=r<=h:assert inside(full[i],r,r)
 masks=[];counts=[]
 for i,(lo,hi)in enumerate(c.shapes):
   cut=[F(lo+(hi-lo)*j//S,UNIT)for j in range(S+1)]
   assert all(a<=b for a,b in zip(cut,cut[1:]))
   flags=[]
   for a,b in zip(cut,cut[1:]):
      flags.append(any(x<=b and a<=y for x,y in full[i]))
   # Independently check that every interval lies in the union of all
   # marked elementary boxes and every zero mark is truly disjoint.
   covers=merge((a,b)for (a,b),flag in zip(zip(cut,cut[1:]),flags)if flag)
   for a,b in full[i]:assert inside(covers,a,b)
   for (a,b),flag in zip(zip(cut,cut[1:]),flags):
      if not flag:assert all(y<a or b<x for x,y in full[i])
   masks.append(''.join('1'if v else'0'for v in flags));counts.append(sum(flags))
 out=f'{c.n} {S}\n'+'\n'.join(masks)+'\n'
 receipt=dict(K=K,S=S,ordinary=n,states=c.n,entry_words=entry_words,
              invariant_intervals=[len(x)for x in full],invariant_checks=checks,
              active_cells=counts,total_active=sum(counts),total_cells=c.n*S,
              mask_sha256=hashlib.sha256(out.encode()).hexdigest())
 return out,receipt,full

def root_inside(c,domains,w):
 key=c.key(digits(w))
 if key not in c.index:return False
 i=c.index[key];r=F(0)
 for d in digits(w):r=1/(d+r)
 return inside(domains[i],r,r)

def chart_for(mode):
 if Path(mode).is_file():
   p=json.loads(Path(mode).read_text())
   return Chart(p['bans'],p['width'],p['grid'],p['scale'],memory=p.get('memory',2),split=p.get('split',()),group=p.get('group',''))

 if mode=='petal':
   p=json.loads(Path('research/2026-12-20-width/petal.json').read_text())
   return Chart(p['bans'],p['width'],p['grid'],p['scale'],memory=p['memory'],group=p['group'])
 B="111312 12131 13121 1313 213111 21312 3131".split()
 if mode=='wave-small':return Chart(B,155,96,'2.42',memory=1,group='23+12')
 if mode=='wave-tiny':return Chart(B,32,64,'2.42',memory=1,group='23+12')
 if mode=='wave-hub':return Chart(B,80,64,'2.42',split=('11','12','21','111'))
 if mode=='cp26':
   B="11131112 11131113 1312 1313 21113111 2131 31113111 3131".split()
   return Chart(B,64,64,'2.42',split=('11','12','21','111'))
 raise ValueError(mode)

if __name__=='__main__':
 mode,K,S,path=sys.argv[1:];c=chart_for(mode);K=int(K);S=int(S)
 out,receipt,domains=generate(c,K,S)
 if Path(mode).is_file():
   roots=json.loads(Path(mode).read_text()).get("roots",[])
   receipt["roots_inside"]={w:root_inside(c,domains,w)for pair in roots for w in pair}
   assert all(receipt["roots_inside"].values())
 path=Path(path);path.write_text(out);path.with_suffix('.json').write_text(json.dumps(receipt,indent=2)+'\n')
 print(mode,K,S,receipt['total_active'],receipt['total_cells'],receipt['invariant_checks'])

def adaptive(c,K,S):
 """Gap-aligned shape knots, no change in number of subdivisions."""
 _,receipt,domains=generate(c,K,S)
 masks=[];active=[];active_width=[];knots_all=[]
 for i,(lo,hi) in enumerate(c.shapes):
   domain=domains[i]
   # Candidate closed gaps strictly inside the exact open complement.
   gaps=[]
   def floorq(x):return x.numerator*UNIT//x.denominator
   def ceilq(x):return -floorq(-x)
   if F(lo,UNIT)<domain[0][0]:
     a,b=lo,min(hi,floorq(domain[0][0])-1)
     if a<b:gaps.append((b-a,a,b))
   for (_,x),(y,_) in zip(domain,domain[1:]):
     a,b=max(lo,ceilq(x)+1),min(hi,floorq(y)-1)
     if a<b:gaps.append((b-a,a,b))
   if domain[-1][1]<F(hi,UNIT):
     a,b=max(lo,ceilq(domain[-1][1])+1),hi
     if a<b:gaps.append((b-a,a,b))
   knots={lo,hi}
   for _,a,b in sorted(gaps,reverse=True):
     extra={a,b}-knots
     if len(knots)+len(extra)<=S+1:knots|=extra
   while len(knots)<S+1:
     cut=sorted(knots);options=[]
     for a,b in zip(cut,cut[1:]):
       if b-a<2:continue
       support=any(x<=F(b,UNIT) and F(a,UNIT)<=y for x,y in domain)
       options.append((support,b-a,a,b))
     assert options,('too many knots for shape grid',i)
     _,_,a,b=max(options);knots.add((a+b)//2)
   cut=sorted(knots);assert len(cut)==S+1
   flags=[any(x<=F(b,UNIT)and F(a,UNIT)<=y for x,y in domain)for a,b in zip(cut,cut[1:])]
   cover=merge((F(a,UNIT),F(b,UNIT))for (a,b),f in zip(zip(cut,cut[1:]),flags)if f)
   for a,b in domain:assert inside(cover,a,b)
   for (a,b),f in zip(zip(cut,cut[1:]),flags):
    if not f:assert all(y<F(a,UNIT)or F(b,UNIT)<x for x,y in domain)
   masks.append(''.join('1'if f else'0'for f in flags));knots_all.append(cut);active.append(sum(flags))
   active_width.append(str(F(sum(b-a for(a,b),f in zip(zip(cut,cut[1:]),flags)if f),hi-lo)))
 text=f'{c.n} {S} adaptive\n'+''.join(mask+' '+' '.join(map(str,knots))+'\n'for mask,knots in zip(masks,knots_all))
 receipt.update(adaptive=True,active_cells=active,total_active=sum(active),active_width=active_width,
                mask_sha256=hashlib.sha256(text.encode()).hexdigest())
 return text,receipt,domains
