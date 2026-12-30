"""Fully check the surviving norm discriminant factorizations, no CAS."""
from math import prod,isqrt
from arithmetic import heights
F={
 '111231213223313211133132':{2:6,17:1,89:1,157217:1,3292309:1},
 '11311132':{2:10,5:1,13:1},'11311231':{2:10,5:1,13:1},
 '122132333132':{3:4,5:1,37:1,113:1,1237:1},
 '12233132':{2:9,3:2,17:2},'13313231':{2:12,257:1},
 '2132213223':{2:5,3:2,5:1,7:2,17:1,37:1},
 '21323133':{3:2,13:2,37:1,41:1},
 '2231223123':{2:5,3:2,5:1,7:2,17:1,37:1},
}
for w,f in sorted(F.items()):
 for p,e in f.items():
  assert p>=2 and e>0 and all(p%j for j in range(2,isqrt(p)+1))
 assert prod(p**e for p,e in f.items())==heights(w)[0]
 assert not any(p%4==3 and e%2 for p,e in f.items())
 print(w,heights(w)[0], ' '.join(f'{p}^{e}'for p,e in f.items()))
