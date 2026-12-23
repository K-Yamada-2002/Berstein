import TernaryAnnulusGuardPart0
import TernaryAnnulusGuardPart1
import TernaryAnnulusGuardPart2
import TernaryAnnulusGuardBulk
namespace Berstein.TernaryAnnulus.Guard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
set_option maxHeartbeats 0
set_option maxRecDepth 15000
theorem near (k : Int) (hlo : -5 ≤ k) (hhi : k ≤ 5) (hz : k ≠ 0) :
    ∃ enc, checked profile 5 (some k) enc = true := by
  by_cases h : k = (-5 : Int)
  · subst k; exact ⟨tree_m5,checked_m5⟩
  by_cases h : k = (-4 : Int)
  · subst k; exact ⟨tree_m4,checked_m4⟩
  by_cases h : k = (-3 : Int)
  · subst k; exact ⟨tree_m3,checked_m3⟩
  by_cases h : k = (-2 : Int)
  · subst k; exact ⟨tree_m2,checked_m2⟩
  by_cases h : k = (-1 : Int)
  · subst k; exact ⟨tree_m1,checked_m1⟩
  by_cases h : k = (1 : Int)
  · subst k; exact ⟨tree_p1,checked_p1⟩
  by_cases h : k = (2 : Int)
  · subst k; exact ⟨tree_p2,checked_p2⟩
  by_cases h : k = (3 : Int)
  · subst k; exact ⟨tree_p3,checked_p3⟩
  by_cases h : k = (4 : Int)
  · subst k; exact ⟨tree_p4,checked_p4⟩
  by_cases h : k = (5 : Int)
  · subst k; exact ⟨tree_p5,checked_p5⟩
  omega
theorem all_other_positions (s : ℤ → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3) (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d)
    (legal : ArmWindows profile (fun z => (s z).val)) (k : ℤ) (hk : k ≠ 0) :
    ((s k).val : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ 451/100 := by
  have capLow : (18/5 : ℝ) ≤ (profile.cap : ℝ) := by norm_num [profile]
  have hbound := DirectionalGuard.noncentral profile 5 capLow plus minus plus_ok minus_ok
    (fun z l h n => near z (by simpa using l) (by simpa using h) n) s hs fixed legal k hk
  simpa [profile] using hbound
#print axioms all_other_positions
end Berstein.TernaryAnnulus.Guard
