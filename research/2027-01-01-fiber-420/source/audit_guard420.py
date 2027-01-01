from fractions import Fraction as F
from pathlib import Path
import json,sys
J=(F(5,19),F(19,24));T=F(21,5);cap=F('4.199999');R=int(sys.argv[1]);u='11211121112111211121112';v='111112111211121112111211'
def mat(w):
 a,b,c,d=1,0,0,1
 for k in w:a,b,c,d=b,a+int(k)*b,d,c+int(k)*d
 return a,b,c,d
def hull(w):
 a,b,c,d=mat(w);return tuple(sorted((a*x+b)/(c*x+d)for x in J))
def bounds(w,i):
 a,b=hull(w[:i][::-1]);c,d=hull(w[i+1:]);return int(w[i])+a+c,int(w[i])+b+d
assert 4+2*F(1,5)>T>2+2*J[1]
assert all(J[0]<=hull(d)[0]<hull(d)[1]<=J[1]for d in '123')
N=set(Path(f'necessary-{R}.bans').read_text().split());B=set(Path(f'inner-{R}.bans').read_text().split());assert N=={w[::-1]for w in N} and B=={w[::-1]for w in B}
for w,i,a,b in json.load(open(f'necessary-{R}.json'))['bans']:
 assert w in N and bounds(w,i)==(F(a),F(b)) and F(a)>T
# Check every ordinary ternary window by exact tree: arbitrary exterior tails in J.
stack=[('','')];nodes=pruned=accepted=0;top=F(0)
while stack:
 x,y=stack.pop();w=x[::-1]+'3'+y;nodes+=1
 if any(w0 in w for w0 in B):pruned+=1;continue
 a,b=bounds(w,len(x))
 if b<cap:accepted+=1;top=max(top,b);continue
 assert len(x)+len(y)<2*R,(x,y,b)
 stack += [(x+d,y)if len(x)<len(y)else(x,y+d)for d in '123']
assert min(len(u),len(v))>=R and not any(w in x for w in B for x in (u,v)) and all(c in '12'for c in u+v)
# all possible noncentral 3s within radius R of the mark have been excluded by binary stems.
print(json.dumps({'r':R,'necessary':len(N),'inner':len(B),'ordinary_cap':str(cap),'verified_safe_upper':str(top),'nodes':nodes,'pruned':pruned,'accepted':accepted,'stems':[u,v],'near_mark_noncentral_3_count':0,'all_classical_words_at_height_le_4_2_ternary':True},indent=2))
