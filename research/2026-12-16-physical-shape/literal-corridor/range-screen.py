"""Measure where finite literal paths leave the bounded ratio chart."""
from reuse_tree import chart,dec
from pathlib import Path
import json,sys
def main():
 D=json.loads(Path(sys.argv[1]).read_text());limits={155:[0,0],310:[0,0]}
 first={}
 for j,(w,z,a,b,P) in enumerate(D):
  ks=[chart(l,r,a,b)[0][-1] for l,r in P+[[w,z]]];k=min(ks)
  for m,H in limits.items():
   if k<-m:
    H[0]+=1;H[1]+=b-a
    first.setdefault(m,[j,ks,dec(a),dec(b)])
 print('path limits',limits,'first',first,'total',sum(b-a for _,_,a,b,_ in D))
if __name__=='__main__':main()
