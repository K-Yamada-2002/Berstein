"""Kernel checking in small independent declarations, never native_decide."""
from pathlib import Path
import sys
profile=sys.argv[1]
assert profile in ('r7','w13')
P=profile.capitalize()
for idx in range(5):
    Ns=[k for k in range(-20+idx*9,min(-20+(idx+1)*9,21)) if k]
    out=['import GuardSpliceRealization20','namespace Berstein.GuardCases','open Berstein.Splice20',
         'set_option maxRecDepth 6000','set_option maxHeartbeats 0']
    cases=[('bulk','none')]*(idx==0 and profile=='r7')+[(f'm{-k}' if k<0 else f'p{k}',f'(some ({k}))') for k in Ns]
    for tag,arg in cases:
        out += [f'theorem {profile}_kernel_{tag} : replay {profile} {arg} (fixtureLookup {profile}Cases {arg}) = true := by',
                '  decide +kernel', f'#print axioms {profile}_kernel_{tag}']
    out+=['end Berstein.GuardCases','']
    Path(f'{P}GuardKernel{idx}.lean').write_text('\n'.join(out))
