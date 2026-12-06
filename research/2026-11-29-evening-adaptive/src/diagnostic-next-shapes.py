from pathlib import Path
import json,os,subprocess,time
v=Path('terminal.bin').read_bytes()
todo=[(541,-94,25),(556,34,27),(360,-94,29),(542,4,19),(1380,16,0),(540,-23,26),(262,34,5)]
d=Path('shape-controls');d.mkdir(exist_ok=True)
for g,k,t in todo:
 i=(g*281+k+140)*32+t;assert v[i]==1
 mask=bytearray(len(v));mask[i]=1
 p=d/'parent.bin';p.write_bytes(mask)
 tag=f'g{g}-k{k}-t{t}'
 start=time.monotonic()
 with open(d/(tag+'.log'),'w') as f, open(d/(tag+'.err'),'w') as e:
  r=subprocess.run(['timeout','100','./demand-shape','candidate.dat','terminal.bin',str(p),'1','0',str(d/(tag+'.subset'))],env=os.environ|{'SHAPE_CELL':f'{g}/{k}'},stdout=f,stderr=e)
 print(json.dumps(dict(geom=g,bin=k,atom=t,rc=r.returncode,stdout=(d/(tag+'.log')).read_text().strip(),stderr=(d/(tag+'.err')).read_text().strip(),secs=time.monotonic()-start)),flush=True)
