from obstruction_complete_convergents import solve,Path,json
from fractions import Fraction as F
for n in (740,738,736,734,732,730,728,726,724,722,720,718,716):
 for a in ('0.21','0.215','0.22','0.225','0.23','0.235','0.24','0.245'):
  case=(str(F(n,1000)),a,a,'4.1')
  try:
   z=solve(case,cap=7500)
   name=f'new-comp-{n}-{a}.json';Path(name).write_text(json.dumps(z,indent=1)+'\n')
   print('proved',name,z['nodes'],z['seconds'],flush=True)
   break
  except (AssertionError,RecursionError) as e:
   print('unknown',case,str(e)[:100],flush=True)
 else:continue
 break
