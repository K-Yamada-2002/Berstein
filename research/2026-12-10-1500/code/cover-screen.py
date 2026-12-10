"""Finite conservative diagnosis of a fixed marked-tail language; not of whole M."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from fractions import Fraction
import subprocess,sys,json
src=Path(sys.argv[1])
C=[('410a','131,132,231','121/211',Fraction('4.099995'),Fraction('4.100005')),
   ('410b','131,213,312,313','121/211',Fraction('4.099995'),Fraction('4.100005')),
   ('420','131,313','13312/23332',Fraction('4.199999'),Fraction('4.200001')),
   ('420b','131,323','13312/23333',Fraction('4.199999'),Fraction('4.200001'))]
def test(a):
 case,B,R,p=a
 r=subprocess.check_output(['python3','-B',str(src),B,R,str(p),'--nodes','18000','--depth','24'],text=True)
 return dict(chart=case,**json.loads(r))
if __name__=='__main__':
 tasks=[(case,B,R,l+(h-l)*i/80) for case,B,R,l,h in C for i in range(1,80,2)]
 with ProcessPoolExecutor(max_workers=3) as e:
  for r in e.map(test,tasks,chunksize=1):print(json.dumps(r),flush=True)
