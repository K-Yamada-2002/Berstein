import sys,json
from pathlib import Path
from collections import defaultdict,deque
from fractions import Fraction as F
from bisect import bisect_right
repo=Path(sys.argv[1]).resolve();outdir=Path(sys.argv[2]).resolve();outdir.mkdir(parents=True,exist_ok=True);src=repo/'research/2026-12-20-width';sys.path.insert(0,str(src));from chart import Chart,digits,cf_matrix,UNIT,ratio_cuts
h=json.load(open(src/'hazel.json'));u=json.load(open(Path(__file__).with_name('language.json')));assert set(h['bans'])<=set(u['bans'])
a=Chart(tuple(h['bans']),h['width'],h['grid'],h['scale'],split=tuple(h['split']),group=h['group']);b=Chart(tuple(u['bans']),419,208,'2.42',memory=2,split=tuple(h['split']),group='23')
a.write(outdir/'old.chart',64);b.write(outdir/'chart',64)
# Same physical language; this binding recomputes shape, q and hulls exactly.
words=['1122121','1211122'];arms=[]
for w in words:
 i=b.index[b.key(digits(w))];_,_,d,r=cf_matrix(digits(w));q=F(r,d);assert F(b.shapes[i][0],UNIT)<=q<=F(b.shapes[i][1],UNIT)
 lo,hi=[b.lg.endpoint_outer(digits(w),low)for low in (True,False)];width=(hi[0]-lo[1],hi[1]-lo[0]);arms.append((i,w,q,lo,hi,width))
if arms[0][5][1]<arms[1][5][0]:arms.reverse()
A,B=arms;assert A[5][0]>B[5][1];L,H=B[5][0]/A[5][1],B[5][1]/A[5][0];cuts=[F(x,UNIT)for x in ratio_cuts(419,1,'2.42')];k=bisect_right(cuts,L)-1;assert 0<=k<419 and H<=cuts[k+1]
s=(len(A[1])+len(B[1]))%2;row=(2*(A[0]*b.n+B[0])+s)*419+k;atom=104
l,h=F(atom,208),F(atom+1,208)
if len(A[1])%2:l,h=1-h,1-l
lo=3+sum((1-l)*x[3][1]+l*x[4][1]for x in arms);hi=3+sum((1-h)*x[3][0]+h*x[4][0]for x in arms)
guard=F('4032972876912661212132620192206267220895892767688915875107467243397/935356880230286781491948104206719791153315464337715112809093660672');assert guard<lo<hi<F('4.311801590503168318219687')
print(json.dumps({'states':b.n,'row':row,'atom':atom,'state_pair':[A[0],B[0]],'ratio_bin':k,'ratio':[str(L),str(H)],'q':[str(A[2]),str(B[2])],'band':[str(lo),str(hi)],'band_float':[float(lo),float(hi)],'guard':str(guard),'scope':'conditional root; not proved'}));(outdir/'binding.json').write_text(json.dumps({'N':b.n,'row':row,'atom':atom,'states':[A[0],B[0]],'ratio_bin':k,'band':[str(lo),str(hi)],'guard':str(guard)},indent=2)+'\n')
# Geometry mask includes exact ordinary transitions, including allowed partial states.
(outdir/'geometry').write_text(str(b.n)+'\n'+''.join(''.join('1' if x>=0 else '0'for x in e)+'\n'for e in b.edges));(outdir/'empty.rows').write_bytes(b'\n'*(2*b.n*b.n*419))
# Product common-history maps; all new ordinary words are accepted by old graph.
seen=set();pending=deque([()]);m=defaultdict(dict)
while pending:
 w=pending.popleft();ka=a.key(w);kb=b.key(w)
 if kb is None:continue
 assert ka is not None
 key=(ka,kb)
 if key in seen:continue
 seen.add(key)
 if kb in b.index:
  assert ka in a.index;j,i=b.index[kb],a.index[ka];m[j][i]=''.join(map(str,w))
 for d in (1,2,3):pending.append(w+(d,))
for j in range(len(b.index)):
 k=b.partial[j]
 if k<0:continue
 for i,w in m[j].items():
  if i<len(a.partial)and a.partial[i]>=0:m[k][a.partial[i]]=w
  m[k][i]=w
assert len(m)==b.n;print('all mapped; ordinary combined',len(seen),'counts',[len(m[i])for i in range(b.n)])
(outdir/'map.txt').write_text('\n'.join(str(len(m[i]))+' '+' '.join(map(str,m[i]))for i in range(b.n))+'\n');(outdir/'map.json').write_text(json.dumps(m,indent=2)+'\n')

import lzma,shutil
with lzma.open(src/'hazel.txt.xz','rb') as a,(outdir/'old.rows').open('wb') as z:shutil.copyfileobj(a,z)
