from pathlib import Path
from fractions import Fraction as F
import gzip,json,subprocess,shutil,sys,time
root=Path.cwd();source=root/'f525';d=root/'bulk';d.mkdir(exist_ok=True)
known={F('4.1'),F(775,189),F(857,209),F(525,128),F(808,197)}
xs=sorted({F(line.split()[0])for line in gzip.open(root/'repo/research/2026-12-14-balanced-rational/pairs.txt.gz','rt')if F('4.1')<=F(line.split()[0])<=F('4.102')}-known,key=lambda x:(x.denominator,x.numerator))
for t in xs:
 p,n=t.numerator,t.denominator;w=d/str(p);w.mkdir(exist_ok=True)
 for f in ('hulls.txt','extract_first.py','pressure.py'):
  shutil.copyfile(source/f,w/f)
 with (w/'dump.log').open('w')as log:r=subprocess.run([str(source/'dump'),str(p),str(n),'1000000'],cwd=w,stdout=log,stderr=subprocess.STDOUT,timeout=45)
 if r.returncode or not (w/'best-dfs.json').exists() or not (w/'core0.txt').exists():print('FAIL graph',t,flush=True);continue
 shutil.copyfile(w/'best-dfs.json',w/'multi-tiny.json')
 good=False
 for exp in ['1/7','1/8','1/10','1/12','1/16']:
  tag=exp.replace('/','_')
  try:
   with (w/('extract-'+tag+'.log')).open('w')as log:r=subprocess.run(['python3','-BS','extract_first.py','core0.txt',exp],cwd=w,stdout=log,stderr=subprocess.STDOUT,timeout=20)
  except subprocess.TimeoutExpired:continue
  out=w/('many-returns-'+tag+'.json')
  if not out.exists():continue
  # Independent two audits and diameter; any failure remains uncredited.
  ok=True
  for s in ('audit_hole','audit_hole_matrix','diameter','diameter_matrix'):
   with (w/(s+'-'+tag+'.json')).open('w')as log:r=subprocess.run(['python3','-BS',str(root/'work'/f'{s}.py'),str(out)],cwd=w,stdout=log,stderr=subprocess.STDOUT,timeout=20)
   if r.returncode:ok=False;break
  if ok:
   shutil.copyfile(out,w/'accepted.json');d0=json.loads((w/('diameter-'+tag+'.json')).read_text());print('PASS',t,exp,len(json.loads(out.read_text())['returns']),d0['stem_lengths'],d0['diam_K_lower_decimal'],flush=True);good=True;break
 if not good:print('NO accepted',t,flush=True)
