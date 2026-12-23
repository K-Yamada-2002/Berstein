"""Keep the exact case propositions; check one per module using replayFast_eq."""
from pathlib import Path
import re,json,hashlib
d=Path(__file__).resolve().parent
r=d.parent/'lean_r7_20261205'
out=d/'split-r46'
hashes={}
for prefix in ('R7','W13'):
 for p in sorted(r.glob(prefix+'GuardKernel[0-4].lean')):
  s=p.read_text().splitlines(keepends=True)
  assert s[0]=='import GuardSpliceRealization20\n' and s[-1].strip()=='end Berstein.GuardCases'
  hdr=s[:5]
  lines=s[5:-1];assert len(lines)%3==0
  names=[]
  for i in range(0,len(lines),3):
   stmt,tac,pr=lines[i:i+3]
   assert stmt.startswith('theorem ') and tac.strip()=='decide +kernel' and pr.startswith('#print axioms')
   name=p.stem+f'Case{i//3:02d}'
   names.append(name)
   text='import FastGuardBase\n'+''.join(hdr[1:])+stmt+'  rw [← Berstein.FastGuard.replayFast_eq]\n'+tac+pr+s[-1]
   if stmt.startswith('theorem r7_kernel_bulk '):
    # The frozen bulk fixture judgment already has the original kernel proof.
    text='import FastGuardBase\n'+''.join(hdr[1:])+stmt+(
      '  first\n  | exact r7_bulk_ok\n  | rw [← Berstein.FastGuard.replayFast_eq]\n    decide +kernel\n')+pr+s[-1]
   assert stmt in text
   (out/(name+'.lean')).write_text(text)
  (out/p.name).write_text(''.join('import '+n+'\n' for n in names))
  hashes[p.name]={'original_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'cases':len(names)}
(d/'r7-w13-kernel-chunks.json').write_text(json.dumps(hashes,indent=2)+'\n')
