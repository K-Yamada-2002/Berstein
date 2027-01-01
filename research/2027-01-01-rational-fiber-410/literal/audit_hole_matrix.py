from fractions import Fraction as F
from itertools import product
import json,sys,gzip
R=json.load(gzip.open(sys.argv[1],'rt')if sys.argv[1].endswith('.gz')else open(sys.argv[1]));t=F(R['t']);u,v=R['prefix'];P=R['returns'];J=(F(5,19),F(19,24));B=['131','2132','2312','2313','3132']
def mul(X,Y):return tuple(sum(X[2*i+k]*Y[2*k+j] for k in range(2))for i in range(2)for j in range(2))
def tr(X):return X[0],X[2],X[1],X[3]
def mat(w):
 a,b,c,d=1,0,0,1
 for z in reversed(w):
  k=int(z);a,b,c,d=c,d,a+k*c,b+k*d
 return a,b,c,d
H=mul(mul(tr(mat(u)),(0,t.denominator,t.denominator,3*t.denominator-t.numerator)),mat(v))
assert abs(H[0]*H[3]-H[1]*H[2])==t.denominator**2
for p,q in P:assert mul(mul(tr(mat(p)),H),mat(q))in (H,tuple(-x for x in H))
states=sorted({''}|{w[:i]for w in B for i in range(1,len(w))},key=lambda w:(-len(w),w))
def go(s,w):
 for d in w:
  if any((s+d).endswith(b)for b in B):return None
  s=next(x for x in states if (s+d).endswith(x))
 return s
padmap=[]
for i,z in enumerate((u,v)):
 assert z[:2]in ('11','12','21','22')
 s=go('',z);assert s is not None;pad=next((z for z in ('','1','2','3','11','12','21','22','23','31','32','33')if go(s,z+'2222')is not None),None);assert pad is not None;padmap.append([i,s,pad])
 for p in P:assert go(s,p[i])==s
def hull(w):
 a,b,c,d=mat(w);return sorted((a*x+b)/(c*x+d)for x in J)
L=sorted(w[0]for w in P)
indices=[next((i for i,(a,b)in enumerate(zip(w,z))if a!=b),None)for w,z in zip(L,L[1:])]
assert None not in indices
digit_gap=min(hull(str(i))[0]-hull(str(i+1))[1]for i in (1,2));assert digit_gap>0
gap=digit_gap/F(16**max(indices));assert gap>0
G=max(3+hull(w[:2][::-1])[1]+hull(w[3:])[1]for w in map(''.join,product('123',repeat=5))if w[2]=='3' and go('',w)is not None)
assert G==F(139957,34155)
lo=3+hull(u[:16])[0]+hull(v[:16])[0];hi=3+hull(u[:16])[1]+hull(v[:16])[1];assert G<lo<t<hi<F('4.52173')
D=[(19*mat(w[0])[2]+24*mat(w[0])[3])**2 for w in P];Z=R['weights'];Q=R['weight_denominator'];s=F(R['s'])
assert len(Z)==len(P) and sum(Z)>Q and all(z>0 and z**s.denominator*d**s.numerator<Q**s.denominator*576**s.numerator for z,d in zip(Z,D))
print(json.dumps(dict(raw_H=H,loops=len(P),padding_by_suffix=padmap,max_common_prefix_between_left_words=max(indices),left_gap_lower=str(gap),guard=str(G),central_rectangle=[str(lo),str(hi)],guard_margin=str(lo-G),weights_sum=sum(Z),weight_denominator=Q,strict_dimension_lower=str(s)),indent=2))
