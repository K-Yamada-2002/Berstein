"""Concrete legal finite grafts approaching the auxiliary sharp bulk cap."""
from pathlib import Path
from fractions import Fraction as F
from functools import cache
import json,sys,subprocess
p=Path(sys.argv[1]);G=json.loads((p/'sharp25.json').read_text());E=json.loads((p/'sharp-exact.json').read_text());W=G['bans'];V=[w[::-1]for w in W]
def padding(W):
 q=subprocess.check_output([sys.executable,str(Path(__file__).with_name('outward_seams.py')),','.join(W),'25'],text=True);return json.loads(q)
R=padding(W);L=padding(V);sep=R['separator'];assert len(sep)>=25*2+len(max(W,key=len))
def pad(w,J):
 s=max((s for s in J['pads']if w.endswith(s)),key=len);return J['pads'][s]
legal=lambda w,W:all(s not in w for s in W)
cf=lambda w,x: evalcf(w,x)
def evalcf(w,x):
 for z in reversed(w):x=1/(int(z)+x)
 return x
@cache
def box(w):
 a,b=sorted(cf(w,d)for d in (F(1,4),F(4,5)));return a,b
def per(m,k):
 a,b=m;return (a+b*(k+1))[:k]
A,B=E['left'],E['right']
out=[]
for k in [10,15,25,34,50]:
 a,b=per(A,k),per(B,k)
 graft=a[::-1]+'3'+b;assert legal(graft,W)
 target=G['root'][1]; joining=pad(target,R)+sep+pad(graft[::-1],L)[::-1]
 right=target+joining+graft+pad(graft,R)+sep
 left=G['root'][0]+pad(G['root'][0],R)+sep
 assert legal(right,W)and legal(left,W)
 j=len(target+joining)+len(a)+1
 word=left[::-1]+'3'+right; cen=len(left)+j
 assert word[cen]=='3'
 x=box(word[:cen][::-1]); y=box(word[cen+1:])
 lo,hi=3+x[0]+y[0],3+x[1]+y[1]
 out.append(dict(k=k,j=j,right_legal=right,left_legal=left,shift_bracket=list(map(str,(lo,hi))),approx=float((lo+hi)/2)))
print(json.dumps(dict(root=G['root'],checked_grafts=out,arbitrary_length_reason='bounded suffix pads on both chronological sides; target local radius k agrees with the legal extremal sequence'),indent=2))
