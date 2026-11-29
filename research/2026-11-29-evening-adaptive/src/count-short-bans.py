import itertools as it, json, time
from fractions import Fraction as Q
from functools import cache
D='123'; ws=[''.join(x) for x in it.product(D,repeat=3)]
classes=sorted({tuple(sorted({w,w[::-1]})) for w in ws})
test=Q('4.12'); root='1221122'[::-1]+'3'+'221333'
@cache
def enclosure(word):
 a,b,c,d=1,0,0,1
 for j in word:a,b,c,d=b,a+int(j)*b,d,c+int(j)*d
 u,v=Q(a+4*b,c+4*d),Q(4*a+5*b,4*c+5*d)
 return min(u,v),max(u,v)
def screen(B):
 def good(w):return all(x not in B for x in (w[i:i+3] for i in range(len(w)-2)))
 V={''.join(s) for s in it.product(D,repeat=2)}
 while True:
  U={s for s in V if any(good(s+j) and (s+j)[1:] in V for j in D)}
  if U==V:break
  V=U
 def ext(s):
  a=s
  for i in range(29):
   for j in ('123' if len(a)%2==0 else '321'):
    if good(a[-2:]+j) and (a+j)[-2:] in V:a+=j;break
  return enclosure(a)
 X={s:ext(s) for s in V}
 W=[(3+X[x][0]+X[y][0],3+X[x][1]+X[y][1]) for x,y in it.product(V,repeat=2) if good(x[::-1]+'3'+y)]
 return good('1221122') and good('221333'),max((a for a,b in W),default=Q(0)),max((b for a,b in W),default=Q(0)),len(V)
if __name__=='__main__':
 t=time.monotonic()
 keep=[]; counts={}
 for n in range(1,4):
  row=[0]*5
  for asets in it.combinations(classes,n):
   B=set().union(*asets);g,a,b,v=screen(B)
   row[0]+=1
   if not g:continue
   row[1]+=1
   if a>test:row[2]+=1
   elif b<=test:row[3]+=1;keep.append((float(a),sorted(B),v))
   else:row[4]+=1
  counts[n]=row
 print(json.dumps(dict(classes=len(classes),columns=['total','legal arms','too high cap','qualified cap','undecided'],counts=counts,shortlist=keep,seconds=time.monotonic()-t),ensure_ascii=False))
