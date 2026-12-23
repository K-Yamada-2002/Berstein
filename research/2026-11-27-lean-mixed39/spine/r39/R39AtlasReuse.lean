import R39Profile

namespace Berstein.R39Guard
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.GuardCases

theorem same_atlas (I : Input) (D : Atlas) (low : Bool) (l r : List Nat) :
    checkAtlas I D (p low l r) = checkAtlas I D p0 := by
  apply Berstein.GuardedFamily.atlas_same_bans
  cases low <;> rfl

#print axioms same_atlas
end Berstein.R39Guard
