import GapAlphaIdentity

namespace Berstein.GapExclusion
open GapWindows GapFinite GapGreedy

-- Missing roots are refused by the finite cover condition.
example : (roots 19).all (fun w => decide (w ∈ symmetricRoots.drop 1)) = false := by
  decide +kernel

-- An incorrect forbidden word is rejected, including in the full digit alphabet.
example : rejects (parse "22222") = false := by decide +kernel

-- A wrong period digit fails the first-difference certificate.
def badAlpha : Entry :=
  entry true "1212133213121313111" "413121313111" "1312123313121313111" "313121313111"

example : pathTest badAlpha.left true = false := by decide +kernel

end Berstein.GapExclusion
