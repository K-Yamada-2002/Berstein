"""Expose every agreed finite prefix in the existing realization derivation."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
s=s[s.index('theorem realize_path'):s.index('/-- The only search hypothesis')]
s=s.replace('theorem realize_path','theorem realize_path_with_prefixes')
s=s.replace('pref u (w 0).left.length = (w 0).left ∧','(∀ n, pref u (w n).left.length = (w n).left) ∧')
s=s.replace('pref v (w 0).right.length = (w 0).right ∧','(∀ n, pref v (w n).right.length = (w n).right) ∧')
s=s.replace('⟨u,v,ul 0,vr 0,','⟨u,v,ul,vr,')
print('''import PrefixPath

namespace Berstein.PrefixPath
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
''')
print(s.strip())
print('''#print axioms realize_path_with_prefixes
end Berstein.PrefixPath''')
