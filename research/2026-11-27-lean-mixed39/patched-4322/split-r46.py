"""Split independent closed computations, without changing one line of a mathematical body."""
from pathlib import Path
import hashlib,json
d=Path(__file__).resolve().parent
f=d.parent/'lean_20261206_1900/r46-delivery/R46Cases.lean'
s=f.read_text().splitlines(keepends=True)
assert len(s)==206 and s[0]=='import OutwardGuard\n'
assert s[6].startswith('def profile : Profile') and s[-1].strip()=='end Berstein.R46Guard'
checks=s[7:-1]
assert len(checks)==3*66
for j in range(0,len(checks),3):
 assert checks[j].startswith('def tree_')
 assert checks[j+1].startswith('theorem case_') and checks[j+1].strip().endswith('by decide +kernel')
 assert checks[j+2].startswith('#print axioms case_')
out=d/'split-r46';out.mkdir(exist_ok=True)
(out/'R46CasesBase.lean').write_text(''.join(s[:7]+s[-1:]))
wrappers=['import R46CasesBase\n']; gathered=[]
parts=[checks[:3],checks[3:6],checks[6:12],checks[12:18]]+[checks[k:k+3] for k in range(18,len(checks),3)]
for j,part in enumerate(parts):
 name=f'R46CasesPart{j:02d}' 
 (out/(name+'.lean')).write_text('import R46CasesBase\n'+''.join(s[1:6]+part+s[-1:]))
 gathered.extend(part)
 wrappers.append('import '+name+'\n')
assert gathered==checks
(out/'R46Cases.lean').write_text(''.join(wrappers))
(d/'r46-case-split.json').write_text(json.dumps(dict(original_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),original_case_count=66,all_exact_bytes_preserved=True,groups=len(wrappers)-1),indent=2)+'\n')
p=d.parent/'lean_20261206_1900/delivery-dec7/outward'
for m,header,span,n in [('OutwardCases',6,3,42),('OutwardSharpCases',4,2,38)]:
 f=p/(m+'.lean')
 s=f.read_text().splitlines(keepends=True)
 assert s[-1].strip()=='end Berstein.OutwardGuard'
 h=s[:header]; c=s[header:header+span*n]; foot=s[header+span*n:-1]
 assert sum(l.strip().endswith('by decide +kernel') for l in c)==n,(m,len(c))
 assert all(x.startswith('#print axioms') or not x.strip() for x in foot)
 name0=m+'Base'
 (out/(name0+'.lean')).write_text(''.join(h+s[-1:]))
 deps=['import '+name0+'\n']; g=[]
 for j,k in enumerate(range(0,len(c),3*span)):
  name=m+f'Part{j:02d}'; part=c[k:k+3*span]
  (out/(name+'.lean')).write_text('import '+name0+'\n'+''.join(h[1:5] if m=='OutwardCases' else h[1:])+''.join(part+s[-1:]))
  deps.append('import '+name+'\n');g.extend(part)
 assert g==c
 (out/(m+'.lean')).write_text(''.join(deps+['namespace Berstein.OutwardGuard\n']+foot+s[-1:]))
