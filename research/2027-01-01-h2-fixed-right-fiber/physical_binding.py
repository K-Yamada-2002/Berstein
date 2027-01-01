"""Optional bridge to the previous pinned 40-bit numerical witness.
The theorem replays do not require this chart or any rank/cover files.
With original chart available, verify its hash and the physical target
interval included in J. The normalized definition uses the source pair's
base hull extrema (not the smaller H2 hull extrema)."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import json,sys
root=Path(__file__).resolve().parent
p=Path(sys.argv[1]);assert sha256(p.read_bytes()).hexdigest()=='8ebf9c3df98756f5f58741be21344aa61a2c9217ef153b046f2f0f9d34a775fd'
Q=1<<40
chart=[list(map(int,l.split()))for l in p.read_text().splitlines()[1:43]]
R=json.load(open(root/'witness.json'));W=R['witness'];t=F(W['normalized_height']);i,j,sg,*_=R['box']
def matrix(w):
 a,b,c,d=1,0,0,1
 for z in map(int,w):a,b,c,d=b,a+b*z,d,c+d*z
 return a,b,c,d
def project(M,x):
 a,b,c,d=M;return (a*x+b)/(c*x+d)
def ends(w,i):
 M=matrix(w); m0,m1,M0,M1=[F(x,Q)for x in chart[i][5:9]]
 a=sorted(project(M,x)for x in (m0,m1));b=sorted(project(M,x)for x in (M0,M1))
 return (b,a)if len(w)%2 else(a,b)
words=[]
for v in (W['left'],W['right']):
 w=('111111','1231')[v['root']]+v['word'];words.append(w)
 assert matrix(w)[2:]==(v['p'],v['q'])
assert words==['123122113331321','111111231222312113']
assert (len(words[0])^len(words[1]))&1==sg
# The first arm has odd length: the chart-oriented t corresponds to
# physical min + (1-t)*(max-min).
s=1-t if len(words[0])%2 else t
X,Y=ends(words[0],i),ends(words[1],j)
L=3+(1-s)*(X[0][0]+Y[0][0])+s*(X[1][0]+Y[1][0])
H=3+(1-s)*(X[0][1]+Y[0][1])+s*(X[1][1]+Y[1][1])
assert F('4.31161631615486877496')<L<=H<F('4.31161631615486877504')
print(json.dumps(dict(t=str(t),physical_stems=words,chart_states=[i,j],parity=sg,
 actual_physical_height_enclosure=[str(L),str(H)],
 scope='old base-chart normalized target enclosed in explicit rational J; theorem itself does not require chart'),indent=2))
