from fractions import Fraction as F
import json,gzip,sys,math
R=json.load(gzip.open(sys.argv[1],'rt')if sys.argv[1].endswith('.gz')else open(sys.argv[1]));J=(F(5,19),F(19,24));u=R['prefix'][0]
def hull(w):
 a,b,c,d=1,0,0,1
 for k in w:a,b,c,d=b,a+int(k)*b,d,c+int(k)*d
 return sorted((a*x+b)/(c*x+d)for x in J)
L=sorted((hull(u+w[0]),i)for i,w in enumerate(R['returns']))
g=L[-1][0][0]-L[0][0][1];W=hull(u)[1]-hull(u)[0];assert g>0
def power10lower(x):
 k=0
 while x<1:x*=10;k+=1
 return k
out=dict(t=R['t'],dimension_lower=R.get('s'),stem_lengths=list(map(len,R['prefix'])),extreme_loop_indices=[L[0][1],L[-1][1]],diam_K_lower=str(g),diam_K_minus_K_lower=str(2*g),left_stem_width_upper=str(W),diam_K_lower_decimal=float(g),diam_K_minus_K_lower_decimal=float(2*g),left_stem_width_upper_decimal=float(W),diam_K_lower_gt_power10=-power10lower(g))
print(json.dumps(out,indent=2))
