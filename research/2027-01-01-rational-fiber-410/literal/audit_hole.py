from fractions import Fraction as F
from itertools import product
import json,sys,gzip
R=json.load(gzip.open(sys.argv[1],'rt')if sys.argv[1].endswith('.gz')else open(sys.argv[1]));t=F(R['t']);assert F('4.097702')<t<F('4.31135')
u,v=R['prefix'];P=R['returns'];J=(F(5,19),F(19,24));B=('131','2132','2312','2313','3132')
def legal(w):return not any(b in w for b in B)
def recur(H,w,left):
 for z in w:
  a,b,c,d=H;k=int(z)
  H=(c,d,a+k*c,b+k*d)if left else(b,a+k*b,d,c+k*d)
 return H
H=recur(recur((0,t.denominator,t.denominator,3*t.denominator-t.numerator),u,True),v,False)
assert abs(H[0]*H[3]-H[1]*H[2])==t.denominator**2
for l,r in P:assert l and r and recur(recur(H,l,True),r,False) in (H,tuple(-x for x in H))
seams=pads=0;padmap=[]
for i,stem in enumerate((u,v)):
 loops=[w[i]for w in P];assert min(map(len,loops))>=3 and len(stem)>=3 and stem[:2] in ('11','12','21','22')
 assert all(legal(s) for s in [stem]+loops)
 # Collapse identical literal first/last-three interfaces, sufficient for bans of length <=4.
 first={w[:3]for w in loops};last={w[-3:]for w in [stem]+loops}
 for a in last:
  pad=next((z for z in ('','1','2','3','11','12','21','22','23','31','32','33')if legal(a+z+'2222')),None);assert pad is not None;pads+=1;padmap.append([i,a,pad])
  for b in first:assert legal(a+b);seams+=1
def bounds(w):
 a,b=J
 for k in reversed(w):a,b=1/(int(k)+b),1/(int(k)+a)
 return a,b
windows=[w for w in map(''.join,product('123',repeat=5))if w[2]=='3'and legal(w)]
assert len(windows)==60
guard=max(3+bounds(w[:2][::-1])[1]+bounds(w[3:])[1]for w in windows);assert guard==F(139957,34155)
lo=3+bounds(u[:16])[0]+bounds(v[:16])[0];hi=3+bounds(u[:16])[1]+bounds(v[:16])[1]
assert F('4.082')<guard<lo<t<hi<F('4.52173')and lo>guard
h=sorted(bounds(w[0])for w in P);gap=min(h[i+1][0]-h[i][1]for i in range(len(h)-1));assert gap>0
def denom(w):
 c,d=0,1
 for k in w:c,d=d,c+int(k)*d
 return (19*c+24*d)**2
Z=R['weights'];Q=R['weight_denominator'];s=F(R['s']);assert len(Z)==len(P) and sum(Z)>Q
assert all(z>0 and z**s.denominator*denom(w[0])**s.numerator<Q**s.denominator*576**s.numerator for z,w in zip(Z,P))
print(json.dumps(dict(raw_H=H,loops=len(P),min_left_loop_length=min(len(w[0])for w in P),max_left_loop_length=max(len(w[0])for w in P),min_right_loop_length=min(len(w[1])for w in P),max_right_loop_length=max(len(w[1])for w in P),seam_interface_pairs=seams,padding_interfaces=pads,padding_words=sorted(padmap),guard=str(guard),central_rectangle=[str(lo),str(hi)],guard_margin=str(lo-guard),exact_min_gap=str(gap),weights_sum=sum(Z),weight_denominator=Q,strict_dimension_lower=str(s)),indent=2))
