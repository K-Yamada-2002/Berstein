"""Actual suffix shape boxes; separable over suffix/parity/context states.
Requires physical prefix length >= requested lookback.
"""
from runpy import run_path
globals().update({k:v for k,v in run_path("shape-certificate.py").items() if not k.startswith("__")})

def suffixes(lookback):
 a={("",s) for s in P}
 for _ in range(lookback):a={(w+d,D[s,d]) for w,s in a for d in "123" if (s,d) in D}
 x={}
 for w,s in a:
  l,h=cf(w[::-1],Q(0),Q(1))
  k=(s,w[-2:])
  old=x.get(k,(l,h))
  x[k]=min(l,old[0]),max(h,old[1])
 return x

def main():
 path=Path(sys.argv[1]);R=graph(path)
 meta=json.loads(path.with_suffix(".json").read_text())
 for i in (4,6,8):
  z=suffixes(i);strict=0;width=Q(0)
  for (s,par,t),(b,l,h) in zip(meta["geometry"],R):
   assert par==b
   if (s,t) in z:
    a,e=z[(s,t)]
    assert max(a,l)<=min(e,h), (s,par,t)
    strict+=int(a>l or e<h)
    width+=min(e,h)-max(a,l)
   else:strict+=1
  links=0
  for (s,t),(a,b) in z.items():
   for d in "123":
    if (s,d) in D:
     c,e=z[D[s,d],(t+d)[-2:]]
     assert c<=1/(int(d)+b)<=1/(int(d)+a)<=e
     links+=1
  print(i,links,strict,'of',len(R),'combined width',float(width),'111/11',z[('111','11')])
 a,b=("1221111","1113211")
 def e(w,minimum):
  return cf(w, *extreme(context(w),(len(w)%2==0)==minimum))
 l=[e(w,True) for w in (a,b)];h=[e(w,False) for w in (a,b)]
 def knot(j,side):
  return 3+sum(((64-j)*x[side]+j*y[side])/64 for x,y in zip(l,h))
 L,U=Q("4.34350056"),Q("4.3437003")
 assert knot(8,1)<L<knot(9,0)<knot(61,1)<U<knot(62,0)
 print("A atoms 8..61 (zero-based)")
if __name__=="__main__":main()
