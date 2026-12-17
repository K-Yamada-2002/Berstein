"""Materialize disjoint paths for the exact nine-round balanced cover."""
from flatten9 import partition
from pathlib import Path
from importlib.machinery import SourceFileLoader
keep=SourceFileLoader("auditbal",str(Path(__file__).with_name("audit-balanced.py"))).load_module().keep
import json,sys

def main():
 T=json.loads(Path(sys.argv[1]).read_text());D=json.loads(Path(sys.argv[2]).read_text())
 assert D['mode']=='unconstrained'
 patches={j:(j,k,w,z,a,b,U) for j,k,w,z,a,b,U in D['tests']}
 def expand(w,z,a,b,U,path):
  if not U: yield (w,z,a,b,path);return
  for p,q,(_,_,l,r,V) in partition(U,a,b):
   yield from expand(l,r,p,q,V,path+[[w,z]])
 out=[]
 for j,(w,z,a,b,P) in enumerate(T):
  if j not in patches:
   out.append((w,z,a,b,P));continue
  _,k,l,r,A,B,U=patches[j]
  assert (a,b)==(A,B) and [l,r]==P[k-1]
  out.extend(expand(l,r,a,b,U,P[:k-1]))
 assert all(len(P)==9 and all(keep(l,r) for l,r in P+[[w,z]]) for w,z,a,b,P in out)
 assert sum(b-a for w,z,a,b,P in out)==sum(b-a for w,z,a,b,P in T)
 Path(sys.argv[3]).write_text(json.dumps(out,separators=(',',':'))+'\n')
 print('balanced literal leaves',len(out))
if __name__=='__main__':main()
