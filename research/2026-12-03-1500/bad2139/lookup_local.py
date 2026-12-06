from fractions import Fraction as F
from pathlib import Path
import json
D=1<<48
def cfmat(w):
 a,b,c,d=1,0,0,1
 for q in map(int,w):a,b,c,d=b,a+q*b,d,c+q*d
 return a,b,c,d
def read(prefix):
 m=json.loads(Path(prefix+'.json').read_text())
 s=iter(Path(prefix+'.dat').read_text().split())
 assert next(s)=='FREIMAN_DYADIC_GRAPH_V1'
 get=lambda:int(next(s));iv=lambda:(F(get(),D),F(get(),D))
 n,e,l,h,t,p,_=[get() for _ in range(7)]
 bands=[iv()for _ in range(t)]
 for _ in range(3*p):get()
 grid=[iv()for _ in range(h-l+2)]
 S=[]
 for i in range(n):
  iv();get();shape=iv();anc=get();Nt=get();tails=[iv()for _ in range(Nt)]
  tr=[]
  for j in range(e):
   v=get()
   tr.append(None if v<0 else [v,*[get()for _ in range(10)]])
  a,b=tr[0][-2:];assert a==anc
  S.append((shape,tails[a],tails[b]))
 assert next(s,None) is None
 return m,l,h,bands,grid,S
