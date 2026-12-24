import json,subprocess,sys
from pathlib import Path
base=Path('../../hazel/Berstein-2026-12-23-evening-Hazel-frontier')
m=base.joinpath('shape.mask').read_text().split()[2:]
j=json.load(open('../frontier-stats/reroute-final.json'))
for rec in j['top'][:12]:
 row=rec['row'];a,b=rec['states'];atoms=rec['atoms']
 shapes=[]
 for state in (a,b):
  live=[i for i,z in enumerate(m[state])if z=='1'];shapes.append([live[0],live[len(live)//2],live[-1]+1])
 for atom in sorted(set(atoms[i]for i in [0,len(atoms)//4,len(atoms)//2,3*len(atoms)//4,len(atoms)-1])):
  for sx,sy,k in [(shapes[0][1],shapes[1][1],32),(shapes[0][0],shapes[1][2],0),(shapes[0][2],shapes[1][0],64)]:
   p=subprocess.run(['./points',str(base/'chart'),'empty.rows',str(row),str(atom),'16',str(sx),str(sy),str(k),'12','1000000','4096'],capture_output=True,text=True)
   if p.returncode:raise RuntimeError(p.stderr)
   z=json.loads(p.stdout);print(json.dumps(dict(row_query=rec['row'],multiplicity=rec['multiplicity'],**z)),flush=True)
