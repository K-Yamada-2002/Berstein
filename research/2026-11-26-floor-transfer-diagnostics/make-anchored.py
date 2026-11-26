"""Build defect-specific derivative reference variant of the generic V1 compiler."""
from pathlib import Path
src=Path('generate.py').read_text()
def rep(x,y):
 global src
 assert src.count(x)==1,x
 src=src.replace(x,y)
rep('def proof_data(bans,memory,depth,spine,grid,width,pitch,steps,syntactic):','def proof_data(bans,memory,depth,spine,grid,width,pitch,steps,syntactic,special=False):')
rep(" roots=[('12123121231211','2123313312111'),('1212312123122','2123313312121'),('1211','1311'),('1221','1332')]",
''' L=('1212312123121121111111','32113211')
 R=('21233133121111111211','2221111111')
 actual=(L[0]+L[1],R[0]+R[1])
 roots=[('12123121231211','2123313312111'),('1212312123122','2123313312121'),actual,actual[::-1]]
 special_anchors={hist(x):canonical('',block) for x,block in zip(actual,(L[1],R[1]))} if special else {}
 assert not special or (len(special_anchors)==2 and all(hist(x)==hist(x+t) for x,t in zip(actual,(L[1],R[1]))))
 def anchor(k):return special_anchors.get(k,pair(k[0],k[1])[0])
''')
rep(" ext=list(dict.fromkeys(ext))",
''' extra=set()
 if special:
  for i,j in ((2,3),(4,5),(6,7),(8,10)):
   a,b=L[1][:i],R[1][:j]
   aa=[a[:-1]+d for d in S]; bb=[b[:-1]+d for d in S]
   extra.update(product(aa,bb));extra.update(product(bb,aa))
 ext=list(dict.fromkeys(ext+[q for ab in sorted(extra) for q in ab]))''')
rep("   0<len(u)+len(v)<=depth or (0<len(u)==len(v)<=spine)]",
'''   0<len(u)+len(v)<=depth or (0<len(u)==len(v)<=spine)]
 pairs=sorted(set(pairs+[(ext.index(u),ext.index(v),0) for u,v in extra]
                  ).difference((ext.index(u),ext.index(v),1) for u,v in extra))''')
rep("  A,B=map(tail,pair(s,par))\n  W=envelope([ratio(prod(sub(A,B) if par else sub(B,A),add(point(1),prod(point(r),A))),add(point(1),prod(point(r),B))) for r in R])",
'''  X,B=map(tail,pair(s,par)); A=tail(anchor(k))
  W=prod(prod(sub(X,B) if par else sub(B,X),add(point(1),prod(R,A))),
         ratio(add(point(1),prod(R,A)),prod(add(point(1),prod(R,X)),add(point(1),prod(R,B)))))''')
rep("  anch=tailid(pa)","  anch=tailid(anchor(k))")
rep("   ch=pair(child[0],child[1])[0]\n   assert xa==prepend(u,ch)","   ch=anchor(child)")
rep("   if xa==pa:","   if prepend(u,ch)==anchor(k):")
rep("   dr=ratio(point(1),add(point(d),prod(point(c),lo)))","   dr=ratio(point(1),add(point(d),prod(point(c),tail(anchor(k)))))")
rep("     tags=len(factors),shape_steps=steps","     tags=len(factors),extra=sorted(extra),anchor_overrides=[(ix[k],*t) for k,t in special_anchors.items()],shape_steps=steps")
rep(" a=p.parse_args();assert U%a.grid==0"," p.add_argument('--special',action='store_true');a=p.parse_args();assert U%a.grid==0")
rep("a.shape_steps,a.syntactic_tags)","a.shape_steps,a.syntactic_tags,a.special)")
Path('anchored.py').write_text(src)
