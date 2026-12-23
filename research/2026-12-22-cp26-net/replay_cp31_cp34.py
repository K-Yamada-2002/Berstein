"""Independent guarded proximity complement union with asymmetric root."""
import os,json
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
import replay as R
D=R.here/'cp30-extension';manifest=json.loads((D/'asym-manifest.json').read_text())
assert len(manifest)==2
sets=[]
with TemporaryDirectory() as temp:
 work=Path(temp)
 for name in ['net','net_replay']:
  R.run([os.environ.get('CXX','c++'),'-O3','-std=c++20',R.here/(name+'.cpp'),'-o',work/name])
 for e in manifest:
  R.B=' '.join(e['bans']);R.BAN=R.B.replace(' ',',')
  c=R.Chart(tuple(e['bans']),32,96,'2.42',memory=1,group='')
  c.write(work/'chart',64);assert R.digest(work/'chart')==e['chart_sha256']
  assert e['hi']=='4.19' and e['eps']=='0.00000001'
  R.guards(e,e['eps'])
  for w,st in zip(e['pair'],e['state']):assert c.index[c.key(tuple(map(int,w)))]==st
  a,b=e['pair'];i,j=e['state'];args=[i,a,j,b,e['lo'],e['hi'],e['eps']]
  trace=work/'trace.tsv';env=os.environ.copy();env['LEAVES']=str(trace)
  out=R.run([work/'net',work/'chart',*args,100000000,10000],status=2,env=env)
  gaps=D/e['gaps'];assert out.startswith('complete 1 ') and out.splitlines()[1:]==gaps.read_text().splitlines()
  assert R.digest(trace)==e['sha256']
  print(e['mode'],R.run([work/'net_replay',work/'chart',R.B,*args,trace,gaps]),flush=True)
  sets.append([tuple(map(int,l.split())) for l in gaps.read_text().splitlines()])
  trace.unlink()
 X,Y=sets
 assert F(manifest[0]['lo'])==F('4.1699999')
 assert all(F(a,R.Q)>F(manifest[1]['lo']) for a,b in X)
 assert all(b<c or d<a for a,b in X for c,d in Y)
 print('Verified combined mesh [4.1699999,4.19] to 1e-8.')
