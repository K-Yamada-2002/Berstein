from audit import *
from q3 import Q3
D=json.load(open('exact-roots.json'));q=F(D['probe'])
def shapes(w):
 A,B,C,D=mat(w);return str(F(C,D))
def geom(u,v):
 a,b=interval(u);c,d=interval(v);return dict(left_len=len(u),right_len=len(v),shape=[shapes(u),shapes(v)],widths=[text(b-a),text(d-c)],ratio=text((b-a)/(d-c)),sum_hull=[text(3+a+c),text(3+b+d)],normalized_probe=[text((q-3-a-c)/(b+d-a-c))])
roots=[]
for r in D['roots']:
 rec=geom(*r['root'])
 rec['left_extrema_rectangle']=geom(*r['left']['outward'])
 rec['right_extrema_rectangle']=geom(*r['right']['outward'])
 roots.append(rec)
print(json.dumps(roots,indent=2))
