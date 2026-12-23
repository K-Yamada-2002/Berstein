"""Exact finite proximity chain below CP26; all 234 outer holes repaired."""
import os,json
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
import replay as R
D=R.here/'kf-extension'
def read(n):return json.loads((D/(n+'.json')).read_text())
chain=read('chain');recs=read('receipts');gaps=read('gaps')
fills=read('fills');free=read('free-fills');short=read('short-fills')
assert len(chain)==len(recs)==13 and len(gaps)==234
assert len(fills)==193 and len(free)==26
front=F('4.216371')
for e in chain:
 assert F(e['lo'])==front and F(e['hi'])>front
 front=F(e['hi'])
assert front==F('4.242642')
with TemporaryDirectory() as temp:
 work=Path(temp)
 for name in ['net','net_replay','net_exclude']:
  R.run([os.environ.get('CXX','c++'),'-O3','-std=c++20',R.here/(name+'.cpp'),'-o',work/name])
 def chart(bans,group,sha):
  R.B=' '.join(bans);R.BAN=R.B.replace(' ',',')
  c=R.Chart(tuple(bans),32,96,'2.42',memory=1,group=group)
  c.write(work/'chart',64)
  assert R.digest(work/'chart')==sha
  return c
 c=chart(['131'],'23+12','da20ec57a49e8e37e59e59469ae1718c17653fda25674d5511c0fcc5e487cddb')
 def state(e):
  for w,st in zip(e['pair'],e['state']):assert c.index[c.key(tuple(map(int,w)))]==st
 eps='0.00000001';all_gaps=[]
 for i,(e,r) in enumerate(zip(chain,recs)):
  assert r['entry']==i
  state(e);f=D/f'gaps-{i}.tsv' if r['status']==2 else None
  if f:all_gaps += [dict(entry=i,gap=list(map(int,l.split()))) for l in f.read_text().splitlines()]
  print('kf chain',i,R.replay_net(work,e,eps,r,f,D/f'exclusion-{i}.log' if f else None),flush=True)
 assert all_gaps==gaps
 filled=set()
 def fill(e):
  i=e['gap'];a,b=gaps[i]['gap']
  assert i not in filled and e['passed'] and F(e['lo'])<=F(a,R.Q)<F(b,R.Q)<=F(e['hi'])
  state(e)
  print('kf fill',i,R.replay_net(work,e,eps,e),flush=True)
  filled.add(i)
 for e in fills:fill(e)
 for mode,bans,sha in [('kf',['131'],'41608d5500497d00ddaf8abdaa68c92d3704abcd519f8ab9868752a706a20aae'),('cp28',next(e['bans'] for e in free if e['mode']=='cp28'),'64923f5299d5105daa5a8bc8bacad844069c6e7c358ca279772fd5b1711617af')]:
  c=chart(bans,'',sha)
  for e in free:
   if e['mode']==mode:
    assert e['bans']==bans
    fill(e)
 for mode,sha in [('cp26-11111','8b0aaeca61a8f83265ffda90b0bc9bbd0747fd24bc8d8ed082eee7b27c5df9ac'),('cp26-1113111','b2804a0eb4e2f9a544e635edbf96740254b83d88efcd9e3589cbe7adfaca434a')]:
  bans=next(e['bans'] for e in short if e['mode']==mode)
  c=chart(bans,'',sha)
  for e in short:
   if e['mode']==mode:
    assert e['bans']==bans
    fill(e)
 missing=[]
 for i,g in enumerate(gaps):
  if i in filled:continue
  a,b=map(lambda t:F(t,R.Q),g['gap'])
  e=chain[g['entry']]
  assert F(e['lo'])<a<b<F(e['hi'])
  missing.append(b-a)
 assert not missing and len(filled)==len(gaps)
 print('13 chain entries, 234 complementary repairs; full distance <= 1e-8.')
