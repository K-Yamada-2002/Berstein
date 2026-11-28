"""Diagnostic expansion only: new legitimate extra pairs; never an interval certificate."""
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
from itertools import product
import json
p=Path('candidate.dat').read_text().splitlines(); h=p[0].split();T,P=map(int,h[5:7])
old={tuple(map(int,x.split())) for x in p[1+T:1+T+P]}
meta=json.load(open('candidate.json'));ext=meta['ext']
def den(w):
 a,b=0,1
 for x in map(int,w):a,b=b,a+x*b
 return b
r=[(len(w),den(w)) for w in ext]
add=[]
for i,j in product(range(len(ext)),repeat=2):
 a,b=sorted((r[i][0],r[j][0]))
 if not (1<=a<=3 and 4<=b<=6 and 6<=a+b<=8):continue
 u,v=sorted((r[i][1],r[j][1]));rat=Q(v,u)
 if Q(3,2)<rat<=4 and (i,j,0) not in old:add.append((i,j,0))
assert len(set(add))==len(add) and {(j,i,t)for i,j,t in add}==set(add)
h[6]=str(P+len(add));p[0]=' '.join(h);p[1+T+P:1+T+P]=[' '.join(map(str,x)) for x in add]
Path('pair-ablation.dat').write_text('\n'.join(p)+'\n')
meta['pair_ablation']=dict(from_pairs=P,added=len(add),length=[6,8],continuant_ratio=['3/2','4'])
Path('pair-ablation.json').write_text(json.dumps(meta,indent=2)+'\n')
print(len(add),Counter(tuple(sorted((r[i][0],r[j][0])))for i,j,_ in add))
