import R43Profile
namespace Berstein.R43Guard.C0
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.R43Guard
set_option maxRecDepth 4000
set_option maxHeartbeats 0
def profile := p [1,1,1,1] [1,3,3]
def tree_m8 : String := "LRLR.LRL..R........RRLR.............."
theorem case_m8 : checked profile 8 (some (-8)) tree_m8 = true := by decide +kernel
def tree_m7 : String := "LRLR.LRL..R........RRLR.............."
theorem case_m7 : checked profile 8 (some (-7)) tree_m7 = true := by decide +kernel
def tree_m6 : String := "LRLR...RRLR.............."
theorem case_m6 : checked profile 8 (some (-6)) tree_m6 = true := by decide +kernel
def tree_m5 : String := "LRLR...RRLR.............."
theorem case_m5 : checked profile 8 (some (-5)) tree_m5 = true := by decide +kernel
def tree_m4 : String := "."
theorem case_m4 : checked profile 8 (some (-4)) tree_m4 = true := by decide +kernel
def tree_m3 : String := "."
theorem case_m3 : checked profile 8 (some (-3)) tree_m3 = true := by decide +kernel
def tree_m2 : String := "."
theorem case_m2 : checked profile 8 (some (-2)) tree_m2 = true := by decide +kernel
def tree_m1 : String := "."
theorem case_m1 : checked profile 8 (some (-1)) tree_m1 = true := by decide +kernel
def tree_p1 : String := "."
theorem case_p1 : checked profile 8 (some (1)) tree_p1 = true := by decide +kernel
def tree_p2 : String := "LR....."
theorem case_p2 : checked profile 8 (some (2)) tree_p2 = true := by decide +kernel
def tree_p3 : String := "L..."
theorem case_p3 : checked profile 8 (some (3)) tree_p3 = true := by decide +kernel
def tree_p4 : String := "L..."
theorem case_p4 : checked profile 8 (some (4)) tree_p4 = true := by decide +kernel
def tree_p5 : String := "LRL......."
theorem case_p5 : checked profile 8 (some (5)) tree_p5 = true := by decide +kernel
def tree_p6 : String := "LRLR.L....RRL............"
theorem case_p6 : checked profile 8 (some (6)) tree_p6 = true := by decide +kernel
def tree_p7 : String := "LRLR.LRL..R.L.........RRLR..L.............."
theorem case_p7 : checked profile 8 (some (7)) tree_p7 = true := by decide +kernel
def tree_p8 : String := "LRLR.LRL..R.L.........RRLR..L.RL................."
theorem case_p8 : checked profile 8 (some (8)) tree_p8 = true := by decide +kernel
theorem near_cases (k : Int) (hn : -8 ≤ k) (hp : k ≤ 8) (hz : k ≠ 0) :
    ∃ enc, checked profile 8 (some k) enc = true := by
  by_cases h : k = (-8 : Int)
  · subst k; exact ⟨tree_m8,case_m8⟩
  by_cases h : k = (-7 : Int)
  · subst k; exact ⟨tree_m7,case_m7⟩
  by_cases h : k = (-6 : Int)
  · subst k; exact ⟨tree_m6,case_m6⟩
  by_cases h : k = (-5 : Int)
  · subst k; exact ⟨tree_m5,case_m5⟩
  by_cases h : k = (-4 : Int)
  · subst k; exact ⟨tree_m4,case_m4⟩
  by_cases h : k = (-3 : Int)
  · subst k; exact ⟨tree_m3,case_m3⟩
  by_cases h : k = (-2 : Int)
  · subst k; exact ⟨tree_m2,case_m2⟩
  by_cases h : k = (-1 : Int)
  · subst k; exact ⟨tree_m1,case_m1⟩
  by_cases h : k = (1 : Int)
  · subst k; exact ⟨tree_p1,case_p1⟩
  by_cases h : k = (2 : Int)
  · subst k; exact ⟨tree_p2,case_p2⟩
  by_cases h : k = (3 : Int)
  · subst k; exact ⟨tree_p3,case_p3⟩
  by_cases h : k = (4 : Int)
  · subst k; exact ⟨tree_p4,case_p4⟩
  by_cases h : k = (5 : Int)
  · subst k; exact ⟨tree_p5,case_p5⟩
  by_cases h : k = (6 : Int)
  · subst k; exact ⟨tree_p6,case_p6⟩
  by_cases h : k = (7 : Int)
  · subst k; exact ⟨tree_p7,case_p7⟩
  by_cases h : k = (8 : Int)
  · subst k; exact ⟨tree_p8,case_p8⟩
  omega
theorem noncentral (s : ℤ → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3) (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d)
    (bans : ArmWindows profile (fun z => (s z).val)) (k : ℤ) (hk : k ≠ 0) :
    ((s k).val : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤
      (profile.cap : ℝ) := by
  apply Berstein.DirectionalGuard.noncentral profile 8 _ bulk bulk (bulk_plus _ _) (bulk_minus _ _)
    (fun k a b c => near_cases k (by simpa using a) (by simpa using b) c) s hs fixed bans k hk
  norm_num [profile,p,p0]
#print axioms noncentral
end Berstein.R43Guard.C0
