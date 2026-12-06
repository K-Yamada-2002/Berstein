"""Generate the diagnostic semantic validator with arbitrary certified reference tails."""
from pathlib import Path
s=Path('base/audit-native.py').read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
rep(" def state_shape(k):return shapes[k]",''' def state_shape(k):return shapes[k]
 overrides={keys[ix]:(p,w) for ix,p,w in m['anchor_overrides']}
 for k,(p,w) in overrides.items():
  d=k[0]
  assert w and good(d+p+w*3)
 def ref(k):
  return overrides[k] if k in overrides else ends(k[0],k[1],'')[0]''')
rep(" B=set()"," B=set();extra={tuple(x) for x in m['extra']}")
rep("  assert flag==(k+l>depth) and (k+l<=depth or 0<k==l<=spine)\n assert len(B)==sum((0<len(a)+len(b)<=depth or 0<len(a)==len(b)<=spine) for a,b in product(X,repeat=2))",'''  if (X[i],X[j]) in extra:assert flag==0
  else:assert flag==(k+l>depth) and (k+l<=depth or 0<k==l<=spine)
 assert len(B)==sum((0<len(a)+len(b)<=depth or 0<len(a)==len(b)<=spine or (a,b) in extra)
                    for a,b in product(X,repeat=2))''')
rep("  a,b=ends(s,sign,'');x,y=approx(a),approx(b)\n  for r in Ri:\n   XX=minus(x,y) if sign else minus(y,x)\n   enclose(wiv,divide(product_box(XX,affine(1,r,x)),affine(1,r,y)))",'''  a,b=ends(s,sign,'');x,y,A=approx(a),approx(b),approx(ref(k))
  assigned[ix]=ref(k);enclose(T[ix],A)
  XX=minus(x,y) if sign else minus(y,x)
  scale=lambda w:affine(1,Ri[1],w)[1]
  lb=lambda w:affine(1,Ri[0],w)[0]
  enclose(wiv,(XX[0]*lb(A)**2/(scale(x)*scale(y)),XX[1]*scale(A)**2/(lb(x)*lb(y))))''')
rep("   ach=ends(j[0],j[1],'')[0]\n   assert eq(ends(s,sign,u)[0],(u+ach[0],ach[1]))","   ach=ref(j)")
rep("    assert eq(a,(u+ach[0],ach[1]))","    assert eq(ref(k),(u+ach[0],ach[1]))")
rep("     Q=divide(affine(1,r,x),affine(d1+r*b1,c1+r*a1,Y))","     Q=divide(affine(1,r,A),affine(d1+r*b1,c1+r*a1,Y))")
rep("  assert len(assigned)==n and eq(assigned[ix],a)","  assert len(assigned)==n and eq(assigned[ix],ref(k))")
rep("approx(ends(k[0],k[1],'')[0])","approx(ref(k))")
Path('audit-anchored.py').write_text(s)
