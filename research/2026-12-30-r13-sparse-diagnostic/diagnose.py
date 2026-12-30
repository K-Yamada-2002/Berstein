"""Count exact sparse replay failures by chart geometry; not a gap test."""
from pathlib import Path
from collections import Counter
from fractions import Fraction
import json,sys
v=sys.argv[1]; rr=list(map(int,sys.argv[2:]))
base=Path(f'lower{v}_true')
lines=(base/'chart').read_text().splitlines();N,W,D,T,Q=map(int,lines[0].split());cuts=list(map(int,lines[N+1].split()))
def rowmeta(r):
 i,j=divmod(r//W//2,N);sign=(r//W)%2;p=r%W
 return {'row':r,'left_state':i,'right_state':j,'sign':sign,'ratio_bin':p,'ratio_lo':str(Fraction(cuts[p*T],Q)),'ratio_hi':str(Fraction(cuts[(p+1)*T],Q))}
out=[]
for k in rr:
 d=base/f'sparse{k}';assert (d/'COMPLETE').exists()
 c=Counter(); zc=Counter(); n=0;rows=0;nrows=0;first=None;repeat={}
 for line in (d/'trim.rows').open():
  r,m,*z=map(int,line.split()); assert len(z)==m; nrows+=1
  if not m:continue
  n+=m; rows+=1
  meta=rowmeta(r)
  if first is None:first=meta|{'deleted_atoms':z}
  c[(meta['left_state'],meta['right_state'],meta['sign'])]+=m
  zc.update(z)
  if len(repeat)<6 or r in repeat:repeat[r]=z
 ctop=[{'left_state':k[0],'right_state':k[1],'sign':k[2],'deleted_atoms':n} for k,n in c.most_common(12)]
 out.append({'round':k,'total_target_rows':nrows,'rows_with_deletion':rows,'deleted_atoms':n,'first_failed_cell':first,'first_six_failed_rows':[rowmeta(r)|{'deleted_atoms':z} for r,z in repeat.items()],'top_pair_deletions':ctop,'max_atom_deletions':zc.most_common(12),'occupied_pairs':len(c)})
print(json.dumps(out,indent=2))
