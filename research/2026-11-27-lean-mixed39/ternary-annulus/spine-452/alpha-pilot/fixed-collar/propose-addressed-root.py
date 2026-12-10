"""Expose exact physical words and indices in the existing wide root proof."""
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
z=s[s.index('theorem wide_entry'):s.index('def coveredWide')]
z=z.replace('theorem wide_entry','theorem addressed_entry')
z=z.replace('p.leftRoot <+: s.left.map Subtype.val ∧ p.rightRoot <+: s.right.map Subtype.val ∧ x ∈ s.target',
  's.left = B.chart.arms.left ∧ s.right = B.chart.arms.right ∧\n      s.li = leftIndex I B ∧ s.ri = rightIndex I B ∧ x ∈ s.target')
z=z.replace('exact ⟨s,pl,pr,','exact ⟨s,rfl,rfl,rfl,rfl,')
print('''import TernaryAnnulusWide
import FixedExceptionLimit

namespace Berstein.FixedExceptionSuffix
open HallRay.ContinuedFraction Berstein.GraphCertificate Berstein.TernaryGraphLift
open Berstein.DirectChart Berstein.GuardCases Berstein.GuardTree Berstein.Splice20 Berstein.Pad20
open Berstein.SemanticAtlas Berstein.SuffixTransport Berstein.PeriodicLabels Berstein.ProfilePaths
open Berstein.RootBridge Berstein.GuardedFamily Berstein.TernaryMarkovReceipt
open Berstein.TernaryAnnulus.WideRoot
''')
print(z.strip())
print('''#print axioms addressed_entry
end Berstein.FixedExceptionSuffix''')
