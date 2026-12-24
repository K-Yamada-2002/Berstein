"""Local exact image-hull acceptance and mutation against fixed nonclosed mask."""
from pathlib import Path
from hull_check import C,tri
import json
x=C('subset18only.graph','tri18-r0-1.mask')
a=len(x.M[0])-1;b=next(i for i,(j,w,m) in enumerate(x.M[0]) if w=='2');P=(*x.S[0][-2:],*x.S[0][-2:])
cases=[]
for t in (0,1):
    T=tri(7,54,t);before=x.hull_hits
    x.monotone(0,0,1,T)
    x.check_image(0,0,1,T,P,a,b)
    cases.append({'parent':[0,0,1,7,54,t],'intersected_child_triangles':x.hull_hits-before})
print(json.dumps({'local_one_step':cases,'closed_table':False}))
# Remove a known geometrically touched child triangle (determine by exact reruns).
orig=x.B
for q in range(2,7):
 for z in range(q+59,q+81):
  for t in (0,1):
   k=x.id(0,0,0,q,z,t)
   if not orig[k]:continue
   y=bytearray(orig);y[k]=0;x.B=bytes(y)
   try:
    x.check_image(0,0,1,tri(7,54,0),P,a,b)
   except AssertionError as e:
    assert 'missing_child' in str(e)
    print(json.dumps({'mutation_rejected_child':[0,0,0,q,z,t],'error':str(e)}))
    raise SystemExit(0)
raise AssertionError('no touched child mutation')
