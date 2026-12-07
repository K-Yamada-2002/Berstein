import SevenC7Part0
import SevenC7Part1
import SevenC7Part2
import SevenC7Part3
import SevenC7Part4
namespace Berstein.SevenGuard.C7
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.SevenGuard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
theorem near_cases (k : Int) (hn : -10 ≤ k) (hp : k ≤ 10) (hz : k ≠ 0) :
    ∃ enc, checked profile 10 (some k) enc = true := by
  by_cases h_m1 : k = (-1 : Int)
  · subst k; exact ⟨tree_m1,case_m1⟩
  by_cases h_p1 : k = (1 : Int)
  · subst k; exact ⟨tree_p1,case_p1⟩
  by_cases h_m2 : k = (-2 : Int)
  · subst k; exact ⟨tree_m2,case_m2⟩
  by_cases h_p2 : k = (2 : Int)
  · subst k; exact ⟨tree_p2,case_p2⟩
  by_cases h_m3 : k = (-3 : Int)
  · subst k; exact ⟨tree_m3,case_m3⟩
  by_cases h_p3 : k = (3 : Int)
  · subst k; exact ⟨tree_p3,case_p3⟩
  by_cases h_m4 : k = (-4 : Int)
  · subst k; exact ⟨tree_m4,case_m4⟩
  by_cases h_p4 : k = (4 : Int)
  · subst k; exact ⟨tree_p4,case_p4⟩
  by_cases h_m5 : k = (-5 : Int)
  · subst k; exact ⟨tree_m5,case_m5⟩
  by_cases h_p5 : k = (5 : Int)
  · subst k; exact ⟨tree_p5,case_p5⟩
  by_cases h_m6 : k = (-6 : Int)
  · subst k; exact ⟨tree_m6,case_m6⟩
  by_cases h_p6 : k = (6 : Int)
  · subst k; exact ⟨tree_p6,case_p6⟩
  by_cases h_m7 : k = (-7 : Int)
  · subst k; exact ⟨tree_m7,case_m7⟩
  by_cases h_p7 : k = (7 : Int)
  · subst k; exact ⟨tree_p7,case_p7⟩
  by_cases h_m8 : k = (-8 : Int)
  · subst k; exact ⟨tree_m8,case_m8⟩
  by_cases h_p8 : k = (8 : Int)
  · subst k; exact ⟨tree_p8,case_p8⟩
  by_cases h_m9 : k = (-9 : Int)
  · subst k; exact ⟨tree_m9,case_m9⟩
  by_cases h_p9 : k = (9 : Int)
  · subst k; exact ⟨tree_p9,case_p9⟩
  by_cases h_m10 : k = (-10 : Int)
  · subst k; exact ⟨tree_m10,case_m10⟩
  by_cases h_p10 : k = (10 : Int)
  · subst k; exact ⟨tree_p10,case_p10⟩
  omega
theorem noncentral (s : ℤ → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3) (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d)
    (bans : ArmWindows profile (fun z => (s z).val)) (k : ℤ) (hk : k ≠ 0) :
    ((s k).val : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ (profile.cap : ℝ) := by
  apply Berstein.DirectionalGuard.noncentral profile 10 _ bulk bulk (bulk_plus _ _) (bulk_minus _ _)
    (fun k a b c => near_cases k (by simpa using a) (by simpa using b) c) s hs fixed bans k hk
  norm_num [profile,p,p0,p1]
#print axioms noncentral
end Berstein.SevenGuard.C7
