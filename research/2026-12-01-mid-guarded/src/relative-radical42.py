from sympy import Matrix,eye,sqrt,simplify,expand,collect
import json
def M(s):
 A=eye(2)
 for c in s:A*=Matrix([[0,1],[1,int(c)]])
 return A
def cf(a,b):
 p,q,r,s=M(b)
 z=(p-s+sqrt((s-p)**2+4*r*q))/(2*r)
 assert z>0
 u,v,w,x=M(a)
 return simplify((u*z+v)/(w*z+x))
a=json.load(open('proof/mid-model-maximal.json'))
x,y=(simplify(3+sum(cf(*p)for p in a[k]))for k in ('alpha','beta'))
wx=simplify(y-x)
for k,t in [('low',x),('high',y),('width',wx)]:
 print(k,t,t.evalf(70))
