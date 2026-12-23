"""CP30 proximity down to 4.19 and a finer mesh near 4.2."""
import os,json
from pathlib import Path
from tempfile import TemporaryDirectory
import replay as R
D=R.here/'cp30-extension'
manifest=json.loads((D/'manifest.json').read_text())
R.B=' '.join(manifest['bans']);R.BAN=R.B.replace(' ',',')
with TemporaryDirectory() as temp:
 work=Path(temp)
 c=R.Chart(tuple(manifest['bans']),32,96,'2.42',memory=1,group='')
 c.write(work/'chart',64)
 assert R.digest(work/'chart')=='de60c558a1502a52093f3090d68229f86950d6c54e30b9278ca19d3b12ddca81'
 for name in ['net','net_replay']:
  R.run([os.environ.get('CXX','c++'),'-O3','-std=c++20',R.here/(name+'.cpp'),'-o',work/name])
 for e in manifest['entries']:
  for w,st in zip(e['pair'],e['state']):assert c.index[c.key(tuple(map(int,w)))]==st
  print('CP30',e['lo'],e['hi'],e['eps'],R.replay_net(work,e,e['eps'],e),flush=True)
print('Both CP30 meshes independently verified.')
