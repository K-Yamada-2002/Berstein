from pathlib import Path
import sys,json,subprocess,os
p=Path(sys.argv[1]);d=p/'checkpoints';ob=p/'physical';prv=(d/'fine-p5.bin').read_bytes()
coarse=(d/'fold-p6.bin').read_bytes();fine=(d/'fine-p6.bin').read_bytes()
def pos(g,k,t):return (g*562+k+280)*32+t
targets=[]
for i,b in enumerate(coarse):
 if b:
  cell,t=divmod(i,32);g,k=divmod(cell,281);k-=140
  for j in (2*k,2*k+1):
   o=pos(g,j,t)
   if not fine[o]:targets.append([g,j,t,bool(prv[o])])
assert targets
mem=bytearray(len(fine))
for g,k,t,present in targets:
 mem[pos(g,k,t)]=1
mask=ob/'phase-anomalies.parents.bin';mask.write_bytes(mem)
res=[]
for g,k in sorted({(g,k)for g,k,*_ in targets}):
 z=subprocess.run([str(p/'audit-delta-safe'),str(p/'fine/candidate.dat'),str(d/'fine-p5.bin'),str(g),str(g+1),str(mask)],env=dict(os.environ,AUDIT_BIN_LO=str(k),AUDIT_BIN_HI=str(k+1)),
                  timeout=40,capture_output=True,text=True)
 assert z.returncode in (0,1),z.stderr
 res.append([g,k,json.loads(z.stdout.splitlines()[-1]),z.stderr])
print(json.dumps(dict(targets=targets,checks=res),indent=2))
