"""Single strict independent replay of all 11,508 matched return rows through denominator 300."""
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
from hashlib import sha256
import gzip,json,sys
assert len(sys.argv)==6, 'arguments: BELOW ABOVE BELOW_OVERLAY ABOVE_OVERLAY ORIGINAL_PAIRS_GZ'
below,above,ob,oa,old=map(Path,sys.argv[1:])
sys.path.insert(0,str(below.resolve()))
from verify import cf,image,check_row,guards
H={
 'below':'ce8577694cce2b34fda5adc99955d8b6b37e87cb819ff5ac5d4ff9026b7793dd',
 'above':'951d352f259c8e2b0d16124aeeee7eb9a2c0904a8481718f7dcb36ca9ec3dfe5',
 'below_overlayed':'87d51c475a861084fc2fad65c013e3136349a29e4a108cf48c4e36c65f29edc1',
 'above_overlayed':'bcca21d407fa702ecd7a42ab410718a1a9256d39aacfe6a0cd99323820dc7612',
 'old':'41c30349a49a9335d9e60b69784059ddaf921f04d5431494b61bf641b368d26a'}
def cost(l):
 t,k,u,v,a,b,c,d=l.split();A,C=cf(a),cf(c);return (A[2]+A[3])*(C[2]+C[3])
def overlay(base,overlay_dir,key,count,changed):
 raw=b''.join(p.read_bytes() for p in sorted(base.glob('pairs-[0-9][0-9].txt')));assert sha256(raw).hexdigest()==H[key]
 rows=raw.decode().splitlines();src={Q(l.split()[0]):l for l in rows};assert len(rows)==len(src)==count
 targets={q for q,l in src.items() if cost(l)>=2**50};replacement={}
 for l in (overlay_dir/'overlay.txt').read_text().splitlines():
  q=Q(l.split()[0]);assert q in targets and q not in replacement and cost(l)<2**50
  replacement[q]=l
 assert set(replacement)==targets and len(targets)==changed
 merged=[replacement.get(Q(l.split()[0]),l) for l in rows]
 assert sha256(('\n'.join(merged)+'\n').encode()).hexdigest()==H[key+'_overlayed']
 return merged
B=overlay(below,ob,'below',2685,41);A=overlay(above,oa,'above',2639,31)
O=gzip.decompress(old.read_bytes());assert sha256(O).hexdigest()==H['old'];O=O.decode().splitlines()
assert len(O)==6184
E={Q(p,n) for n in range(1,301) for p in range((41*n+9)//10,113*n//25+1)}
assert len(E)==11508
assert {Q(l.split()[0]) for l in O}=={q for q in E if q.denominator<=220}
assert {Q(l.split()[0]) for l in B}=={q for q in E if q.denominator>220 and q<=Q('4.312')}
assert {Q(l.split()[0]) for l in A}=={q for q in E if q.denominator>220 and q>Q('4.312')}
assert len(B+A+O)==len(E)
guards();all_rows=[];counts=Counter();maxcost=(0,Q(0));seen=set();combined=[]
for l in O+B+A:
 q,k,u,v,a,b,c,d=l.split();q=Q(q);assert q not in seen;seen.add(q)
 assert a[0]!=c[0];x,y=image(a),image(c);assert x[1]<y[0] or y[1]<x[0]
 x=cost(l);assert x<2**50;maxcost=max(maxcost,(x,q));all_rows.append(check_row(l));counts[k]+=1;combined.append(l)
assert seen==E
window=sorted(q for q in E if q<=Q('4.312'));assert window[-1]>Q('4.311801590503168319')
maxgap=max((b-a,a,b) for a,b in zip(window,window[1:]));assert maxgap==(Q(1,1188),Q(1262,297),Q(17,4))
print(json.dumps(dict(total=len(all_rows),old_rows=len(O),new_below=len(B),new_above=len(A),compact_replacements=72,types=dict(counts),stem_centers=sum(r[3] for r in all_rows),min_stem_margin=str(min(r[2] for r in all_rows)),min_commutator=min(r[4] for r in all_rows),max_cost=maxcost[0],max_cost_q=str(maxcost[1]),strict_dimension_lower='1/50',strict_gap_upper=str(maxgap[0]),farey_pair=[str(maxgap[1]),str(maxgap[2])],combined_plaintext_sha=sha256(('\n'.join(combined)+'\n').encode()).hexdigest()),indent=2))
