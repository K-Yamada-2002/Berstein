"""Reject false aliases, narrowing of scale/shape data, and a wrong physical root bin."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json, subprocess, sys
name=sys.argv[1] if len(sys.argv)>1 else 'positive'
template=Path(name+'.dat').read_text().splitlines()
m=json.load(open(name+'.json'))
_,S,E,L,H,T,P,_=template[0].split()
S,E,L,H,T,P=map(int,(S,E,L,H,T,P))
start=1+T+P+H-L+2
n=int(template[start+1].split()[-1])
first=start+2+n
assert template[first]!='-1'
def trial(path,lines,metadata):
 path.joinpath('x.dat').write_text('\n'.join(lines)+'\n')
 path.joinpath('x.json').write_text(json.dumps(metadata))
 return subprocess.run([sys.executable,'-B','audit-native.py',str(path/'x.dat'),str(path/'x.json')],
   stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode
with TemporaryDirectory() as D:
 d=Path(D);assert trial(d,template,m)==0
 x=template[:];r=x[first].split()
 r[-1]=r[-2]
 assert r!=x[first].split()
 x[first]=' '.join(r);assert trial(d,x,m)!=0
 x=template[:];r=x[start+1].split();r[2]=r[1];x[start+1]=' '.join(r)
 assert trial(d,x,m)!=0
 z=json.loads(json.dumps(m));w=next(r for r in z['root'] if r and r['bins'])
 w['bins']=[w['bins'][0]+1]
 assert trial(d,template,z)!=0
print('positive acceptance and three semantic mutation rejections verified')
