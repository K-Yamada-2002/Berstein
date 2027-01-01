#!/usr/bin/env python3
"""Regenerate omitted exact raw matched-state graphs from the pinned finite discovery source.
The expected core hash, entry stem and proof-vector replay remain separate obligations.
Run from the extracted bundle root or any cwd. No network is needed."""
from pathlib import Path
from fractions import Fraction as F
import tempfile,json,hashlib,subprocess,shutil,sys
root=Path(__file__).resolve().parent.parent;graph=root/'graph';idx=json.load(open(graph/'rebuild-index.json'))
sha=lambda p:hashlib.file_digest(Path(p).open('rb'),'sha256').hexdigest()
requested=set(sys.argv[1:]);recs=[x for x in idx if not requested or x['name']in requested];assert recs and (not requested or {x['name']for x in recs}==requested)
with tempfile.TemporaryDirectory(prefix='matched-graph-',dir=graph)as temp:
 d=Path(temp);shutil.copyfile(root/'literal'/'hulls.txt',d/'hulls.txt')
 for full in (False,True):
  if not any(x['full']==full for x in recs):continue
  src=graph/'dump-full.cpp' if full else root/'literal'/'dump-local.cpp';bin=d/('full' if full else'local');subprocess.run(['g++','-O3','-std=c++20',str(src),'-o',str(bin)],check=True)
  for x in recs:
   if x['full']!=full:continue
   dest=root/x['core_path'];base=json.load(open(root/x['base_path']));assert F(base['t'])==F(x['t'])
   if dest.is_file() and sha(dest)==x['sha256']:
    print('already exact',x['name'],flush=True);continue
   t=F(x['t']);log=d/'dump.log'
   with log.open('w')as f:subprocess.run([str(bin),str(t.numerator),str(t.denominator),str(x['maxnodes'])],cwd=d,stdout=f,stderr=subprocess.STDOUT,check=True)
   assert (d/'base-prefix.txt').read_text().split()==base['prefix'],(x['name'],'stem mismatch')
   h=sha(d/'core0.txt');assert h==x['sha256'],(x['name'],h,x['sha256'])
   dest.parent.mkdir(exist_ok=True,parents=True);shutil.copyfile(d/'core0.txt',dest)
   print('regenerated exact',x['name'],x['sha256'],flush=True)
