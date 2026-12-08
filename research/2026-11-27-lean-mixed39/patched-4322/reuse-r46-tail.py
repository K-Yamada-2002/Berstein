"""Use the proven bulk-reuse theorem for the ten exact frozen p23..p32 trees."""
from pathlib import Path
import hashlib,json,re,shutil
d=Path(__file__).resolve().parent
base=d/'split-r46'
shutil.copyfile(d/'BulkReuse.lean',base/'BulkReuse.lean')
p0=(base/'R46CasesPart00.lean').read_text()
frozen=re.search(r'def tree_plusBulk : String := "(.*)"',p0)[1]
cases=[]
for i,k in enumerate(range(23,33),54):
 name=f'R46CasesPart{i:02d}'
 path=base/(name+'.lean');s=path.read_text()
 assert re.search(fr'def tree_p{k} : String := "(.*)"',s)[1]==frozen
 orig=fr'theorem case_p{k} : checked profile 32 (some ({k})) tree_p{k} = true := by decide +kernel'
 rep=f'''theorem case_p{k} : checked profile 32 (some ({k})) tree_p{k} = true := by
  change checked profile 32 (some ({k})) tree_plusBulk = true
  exact reused_right_bulk {k} (by decide)'''
 assert s.count(orig)==1
 s=s.replace('import R46CasesBase','import R46CasesTail').replace(orig,rep)
 path.write_text(s)
 cases.append(k)
(base/'R46CasesTail.lean').write_text('''import R46CasesPart00
import BulkReuse
namespace Berstein.R46Guard
open Berstein.OutwardGuard
set_option maxHeartbeats 0
set_option maxRecDepth 6000
theorem reused_right_bulk (k : ℤ) (hk : 23 ≤ k) :
    checked profile 32 (some k) tree_plusBulk = true := by
  apply checked_from_right_bulk profile 32 16 k tree_plusBulk case_plusBulk
  · decide +kernel
  · change (16 : ℤ) + 6 < k
    omega
#print axioms reused_right_bulk
end Berstein.R46Guard
''')
x={'case_centers':cases,'same_frozen_tree_as_plusBulk':True,
   'encoding_sha256':hashlib.sha256(frozen.encode()).hexdigest(),'tree_nodes':len(frozen),
   'left_depth_bound':16,'fixed_right_length':6,'strict_start_after_right_root':True}
(d/'r46-bulk-reuse.json').write_text(json.dumps(x,indent=2)+'\n')
