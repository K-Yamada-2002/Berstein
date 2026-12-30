from obstruction_general import solve,Path,json
from fractions import Fraction as F
for n in (735,734,733,732,731,730,729,728,727,726,725,724,723,722,721,720,719,718,717,716):
 for a in ('0.21','0.215','0.22','0.225','0.23','0.235','0.24','0.245'):
  case=(str(F(n,1000)),a,a,'4.1')
  try:
   z=solve(case,cap=7500)
   name=f'new-near-{n}-{a}.json';Path(name).write_text(json.dumps(z,indent=1)+'\n')
   print('proved',name,z['nodes'],z['seconds'],flush=True)
   break
  except (AssertionError,RecursionError) as e:
   print('unknown',case,str(e)[:100],flush=True)
 else:continue
 break
