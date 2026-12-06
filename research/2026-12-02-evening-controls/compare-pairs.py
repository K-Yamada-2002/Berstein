import sys,json
from pathlib import Path
from hashlib import sha256
def data(z):
 m=json.loads(Path(z+'.json').read_text());s=Path(z+'.dat').read_text().splitlines()
 _,n,l,a,b,T,p,r=s[0].split()
 n,l,T,p=map(int,(n,l,T,p))
 assert len(m['ext'])==l
 P={tuple([m['ext'][i],m['ext'][j],s]) for i,j,s in map(lambda w:map(int,w.split()),s[1+T:1+T+p])}
 return m,P
a,A=data(sys.argv[1]);b,B=data(sys.argv[2])
assert a['geometry']==b['geometry']
print(dict(old=len(A),new=len(B),removed=len(A-B),added=len(B-A),removed_examples=list(sorted(A-B))[:12],graph=sha256(Path(sys.argv[2]+'.dat').read_bytes()).hexdigest()))
