"""Cross-check a different ratio slice on an actual literal pair."""
from runpy import run_path
from pathlib import Path
globals().update({k:v for k,v in run_path(str(Path(__file__).with_name("shape-certificate.py"))).items() if not k.startswith("__")})

def norm_data(w):
 a,b,c,d=1,0,0,1
 for j in map(int,w):a,b,c,d=b,a+j*b,d,c+j*d
 par=len(w)%2
 z=extreme(context(w),not par)
 return cf(w,*z),cf(w,*extreme(context(w),bool(par))),((c*z[0]+d)**2,(c*z[1]+d)**2),Q(c,d)

def continuations(w,n):
 t=[(w,context(w))]
 for _ in range(n):t=[(v+d,D[s,d]) for v,s in t for d in "123" if (s,d) in D]
 for v,s in t:
  yield cf(v,extreme(s,True)[0],extreme(s,False)[1])

def main():
 if not __debug__:raise RuntimeError("Enable assertions")
 w,z="1221111331111","11132113231111"
 assert w.startswith("1221111") and z.startswith("1113211")
 assert (context(w),len(w)%2,context(z),len(z)%2)==("111",1,"111",0)
 assert not any(b in w or b in z for b in B)
 u,v=norm_data(w),norm_data(z)
 p=Q(509,500);low,hi=u[2][0]/v[2][1],u[2][1]/v[2][0]
 assert p**-1693<low**16<hi**16<p**-1692
 assert all(Q(14,23)<=x[3]<=Q(23,37) for x in (u,v))
 def knot(j,side):
  return 3+sum(((64-j)*x[0][side]+j*x[1][side])/64 for x in (u,v))
 cut=Q("4.34369025529755"),Q("4.34369025529785")
 assert Q("4.34350056")<knot(50,1)<cut[0]<cut[1]<knot(51,0)<Q("4.3437003")
 a,b=list(continuations(w,6)),list(continuations(z,6))
 count=sum(3+x[0]+y[0]<=cut[1] and 3+x[1]+y[1]>=cut[0] for x,y in product(a,b))
 assert count==0
 print("literal A descendant; geometry 251 / bin -106 / slice 3 / atom 50; checked",len(a)*len(b),"rectangles")
if __name__=="__main__":main()
