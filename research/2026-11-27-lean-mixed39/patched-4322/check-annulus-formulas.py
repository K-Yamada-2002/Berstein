"""Check the untrusted formula table against the realized seeds, by exact syntax.
Lean's coefficient-to-real identity is a separate mathematical obligation."""
from pathlib import Path
import sys
from fractions import Fraction
import re,json,hashlib
d=Path(__file__).resolve().parent
prev=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else d.parent/'ternary-annulus'
source=prev/'TernaryAnnulusCoeffs.lean'
formula=source.read_text().split('def formula : Array ScaleExpr := #[\n')[1].split('\n]',1)[0]
tok=re.findall(r'\.(?:rat|coeff|add|sub|mul|div)|[(),/]|-?\d+',formula)
pos=0
def pop(s=None):
 global pos
 t=tok[pos];pos+=1
 if s is not None: assert t==s,(pos,t,s)
 return t
def parse():
 tag=pop()
 if tag=='(':
  x=parse();pop(')');return x
 if tag=='.coeff':return ('coeff',int(pop()))
 if tag=='.rat':
  pop('(');a=int(pop());pop('/');b=int(pop());pop(')')
  return ('rat',Fraction(a,b))
 assert tag in ('.add','.sub','.mul','.div'),(tag,pos)
 return (tag[1:],parse(),parse())
actual=[]
while pos<len(tok):
 actual.append(parse())
 if pos<len(tok):pop(',')
def cc(i):return ('coeff',i)
def q(x,y=1):return ('rat',Fraction(x,y))
def add(a,b):return ('add',a,b)
def sub(a,b):return ('sub',a,b)
def mul(a,b):return ('mul',a,b)
def div(a,b):return ('div',a,b)
p=mul(sub(cc(0),q(3)),q(1,2))
n=mul(sub(q(0),add(cc(0),q(3))),q(1,2))
ev=mul(add(q(11),mul(q(3),cc(0))),q(1,2))
pending=[div(q(1),mul(ev,ev))]
arr=prev/'TernaryAnnulusActualWords.lean'
pairs=re.findall(r'⟨\[([^]]+)\],\[([^]]*)\],\[([^]]*)\],(\d+)⟩',arr.read_text())
def coeff(x):
 w=[{'one':1,'two':2,'three':3}[t] for t in x.split(',') if t]
 a,b,c,e=0,1,1,0
 for k in reversed(w):
  a,b,c,e=c,e,k*c+a,k*e+b
 return a,b,c,e
assert len(pairs)==38
for i in range(76):
 base,pre,end,_=pairs[i//2]
 a,b,c,f=coeff(base); assert b*c-a*f==1
 A,B,C,D=coeff(pre+','+end)
 tail=cc(i+1)
 den=add(mul(q(D),tail),q(C))
 x=div(add(mul(q(B),tail),q(A)),den)
 cross=div(sub(x,p),sub(x,n))
 lead=add(mul(q(f),p),q(c))
 pending.extend((div(mul(sub(p,n),cross),mul(lead,lead)),
  mul(sub(div(mul(q(f),sub(p,n)),lead),q(1)),cross),
  mul(mul(lead,den),div(sub(x,n),sub(p,n)))))
assert len(actual)==len(pending)==229
for i,(a,b) in enumerate(zip(actual,pending)):
 assert a==b,(i,a,b)
print('One common contraction and all 76 triples (V, Z, normalized denominator) match exact syntax')
print('original formula SHA256',hashlib.sha256(source.read_bytes()).hexdigest())
print('original arm SHA256',hashlib.sha256(arr.read_bytes()).hexdigest())
