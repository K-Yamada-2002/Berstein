import R39Profile
namespace Berstein.R39Guard.C3
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard Berstein.R39Guard
set_option maxRecDepth 8000
set_option maxHeartbeats 0
def profile : Profile := p true [1,1,1,1,3,2] [1,3,3,2,1]
def tree_plus : String := "LRLR.LRL..R..LRL.RRLR..L..RLRL...LLRL..R..LRL.R...................................RRLR..L..RLR.LLRL..R..LRLR...RRLR..L..RLR.L........................................."
theorem case_plus : checked profile 16 none tree_plus = true := by decide +kernel
def tree_minus : String := "LRLR.LRL..R..LRL.RRLR..L..RLRL...LLRL..R..LRL.R...................................RRLR..L..RLR.LLRL..R..LRLR...RRLR..L..RLR.L........................................."
theorem case_minus : checked (reversed profile) 16 none tree_minus = true := by decide +kernel
def tree_m16 : String := "LRLR.LRL..R..LRL.RRLR..L..RLR.LLR............................RRLR..L..RLR.LLRL..R..LRLR...R.............................."
theorem case_m16 : checked profile 16 (some (-16)) tree_m16 = true := by decide +kernel
def tree_m15 : String := "LRLR.LRL..R..LRL.RRLR..L..R...................RRLR..L..RLR.LLRL..R..LR..........................."
theorem case_m15 : checked profile 16 (some (-15)) tree_m15 = true := by decide +kernel
def tree_m14 : String := "LRLR.LRL..R..LRL.RRLR...................RRLR..L..RLR.LLRL..R........................."
theorem case_m14 : checked profile 16 (some (-14)) tree_m14 = true := by decide +kernel
def tree_m13 : String := "LRLR.LRL..R..LRL.RR...............RRLR..L..RLR.LLR......................."
theorem case_m13 : checked profile 16 (some (-13)) tree_m13 = true := by decide +kernel
def tree_m12 : String := "LRLR.LRL..R..LRL.R.............RRLR..L..RLR.LLR......................."
theorem case_m12 : checked profile 16 (some (-12)) tree_m12 = true := by decide +kernel
def tree_m11 : String := "LRLR.LRL..R..LR..........RRLR..L..R.............."
theorem case_m11 : checked profile 16 (some (-11)) tree_m11 = true := by decide +kernel
def tree_m10 : String := "LRLR.LRL..R........RRLR.............."
theorem case_m10 : checked profile 16 (some (-10)) tree_m10 = true := by decide +kernel
def tree_m9 : String := "LRLR.LR......RR.........."
theorem case_m9 : checked profile 16 (some (-9)) tree_m9 = true := by decide +kernel
def tree_m8 : String := "LRLR.LR......R........"
theorem case_m8 : checked profile 16 (some (-8)) tree_m8 = true := by decide +kernel
def tree_m7 : String := "LR....."
theorem case_m7 : checked profile 16 (some (-7)) tree_m7 = true := by decide +kernel
def tree_m6 : String := "."
theorem case_m6 : checked profile 16 (some (-6)) tree_m6 = true := by decide +kernel
def tree_m5 : String := "L..."
theorem case_m5 : checked profile 16 (some (-5)) tree_m5 = true := by decide +kernel
def tree_m4 : String := "."
theorem case_m4 : checked profile 16 (some (-4)) tree_m4 = true := by decide +kernel
def tree_m3 : String := "."
theorem case_m3 : checked profile 16 (some (-3)) tree_m3 = true := by decide +kernel
def tree_m2 : String := "."
theorem case_m2 : checked profile 16 (some (-2)) tree_m2 = true := by decide +kernel
def tree_m1 : String := "."
theorem case_m1 : checked profile 16 (some (-1)) tree_m1 = true := by decide +kernel
def tree_p1 : String := "."
theorem case_p1 : checked profile 16 (some (1)) tree_p1 = true := by decide +kernel
def tree_p2 : String := "LR....."
theorem case_p2 : checked profile 16 (some (2)) tree_p2 = true := by decide +kernel
def tree_p3 : String := "L..."
theorem case_p3 : checked profile 16 (some (3)) tree_p3 = true := by decide +kernel
def tree_p4 : String := "."
theorem case_p4 : checked profile 16 (some (4)) tree_p4 = true := by decide +kernel
def tree_p5 : String := "."
theorem case_p5 : checked profile 16 (some (5)) tree_p5 = true := by decide +kernel
def tree_p6 : String := "LRL.RRL............"
theorem case_p6 : checked profile 16 (some (6)) tree_p6 = true := by decide +kernel
def tree_p7 : String := "LRLR.L.........."
theorem case_p7 : checked profile 16 (some (7)) tree_p7 = true := by decide +kernel
def tree_p8 : String := "LRLR.LRL........RRLR..L.............."
theorem case_p8 : checked profile 16 (some (8)) tree_p8 = true := by decide +kernel
def tree_p9 : String := "LRLR.LRL........RRLR..L.............."
theorem case_p9 : checked profile 16 (some (9)) tree_p9 = true := by decide +kernel
def tree_p10 : String := "LRLR.LRL..R..LRL.RRL.................RRLR..L..RLR.L..................."
theorem case_p10 : checked profile 16 (some (10)) tree_p10 = true := by decide +kernel
def tree_p11 : String := "LRLR.LRL..R..LRL............RRLR..L..RLR.LL....................."
theorem case_p11 : checked profile 16 (some (11)) tree_p11 = true := by decide +kernel
def tree_p12 : String := "LRLR.LRL..R..LRL.RRLR..L...................RRLR..L..RLR.LLRL........................."
theorem case_p12 : checked profile 16 (some (12)) tree_p12 = true := by decide +kernel
def tree_p13 : String := "LRLR.LRL..R..LRL.RRLR..L...................RRLR..L..RLR.LLRL........................."
theorem case_p13 : checked profile 16 (some (13)) tree_p13 = true := by decide +kernel
def tree_p14 : String := "LRLR.LRL..R..LRL.RRLR..L..RLRL...L........................RRLR..L..RLR.LLRL..R..LRL.RRL.................................."
theorem case_p14 : checked profile 16 (some (14)) tree_p14 = true := by decide +kernel
def tree_p15 : String := "LRLR.LRL..R..LRL.RRLR..L..RLRL...LL..........................RRLR..L..RLR.LLRL..R..LRLR..............................."
theorem case_p15 : checked profile 16 (some (15)) tree_p15 = true := by decide +kernel
def tree_p16 : String := "LRLR.LRL..R..LRL.RRLR..L..RLRL...LLRL..............................RRLR..L..RLR.LLRL..R..LRLR...RRLR..L...................................."
theorem case_p16 : checked profile 16 (some (16)) tree_p16 = true := by decide +kernel
theorem near_cases (k : Int) (hn : -16 ≤ k) (hp : k ≤ 16) (hz : k ≠ 0) :
    ∃ enc, checked profile 16 (some k) enc = true := by
  by_cases h_m16 : k = (-16 : Int)
  · subst k; exact ⟨tree_m16,case_m16⟩
  by_cases h_m15 : k = (-15 : Int)
  · subst k; exact ⟨tree_m15,case_m15⟩
  by_cases h_m14 : k = (-14 : Int)
  · subst k; exact ⟨tree_m14,case_m14⟩
  by_cases h_m13 : k = (-13 : Int)
  · subst k; exact ⟨tree_m13,case_m13⟩
  by_cases h_m12 : k = (-12 : Int)
  · subst k; exact ⟨tree_m12,case_m12⟩
  by_cases h_m11 : k = (-11 : Int)
  · subst k; exact ⟨tree_m11,case_m11⟩
  by_cases h_m10 : k = (-10 : Int)
  · subst k; exact ⟨tree_m10,case_m10⟩
  by_cases h_m9 : k = (-9 : Int)
  · subst k; exact ⟨tree_m9,case_m9⟩
  by_cases h_m8 : k = (-8 : Int)
  · subst k; exact ⟨tree_m8,case_m8⟩
  by_cases h_m7 : k = (-7 : Int)
  · subst k; exact ⟨tree_m7,case_m7⟩
  by_cases h_m6 : k = (-6 : Int)
  · subst k; exact ⟨tree_m6,case_m6⟩
  by_cases h_m5 : k = (-5 : Int)
  · subst k; exact ⟨tree_m5,case_m5⟩
  by_cases h_m4 : k = (-4 : Int)
  · subst k; exact ⟨tree_m4,case_m4⟩
  by_cases h_m3 : k = (-3 : Int)
  · subst k; exact ⟨tree_m3,case_m3⟩
  by_cases h_m2 : k = (-2 : Int)
  · subst k; exact ⟨tree_m2,case_m2⟩
  by_cases h_m1 : k = (-1 : Int)
  · subst k; exact ⟨tree_m1,case_m1⟩
  by_cases h_p1 : k = (1 : Int)
  · subst k; exact ⟨tree_p1,case_p1⟩
  by_cases h_p2 : k = (2 : Int)
  · subst k; exact ⟨tree_p2,case_p2⟩
  by_cases h_p3 : k = (3 : Int)
  · subst k; exact ⟨tree_p3,case_p3⟩
  by_cases h_p4 : k = (4 : Int)
  · subst k; exact ⟨tree_p4,case_p4⟩
  by_cases h_p5 : k = (5 : Int)
  · subst k; exact ⟨tree_p5,case_p5⟩
  by_cases h_p6 : k = (6 : Int)
  · subst k; exact ⟨tree_p6,case_p6⟩
  by_cases h_p7 : k = (7 : Int)
  · subst k; exact ⟨tree_p7,case_p7⟩
  by_cases h_p8 : k = (8 : Int)
  · subst k; exact ⟨tree_p8,case_p8⟩
  by_cases h_p9 : k = (9 : Int)
  · subst k; exact ⟨tree_p9,case_p9⟩
  by_cases h_p10 : k = (10 : Int)
  · subst k; exact ⟨tree_p10,case_p10⟩
  by_cases h_p11 : k = (11 : Int)
  · subst k; exact ⟨tree_p11,case_p11⟩
  by_cases h_p12 : k = (12 : Int)
  · subst k; exact ⟨tree_p12,case_p12⟩
  by_cases h_p13 : k = (13 : Int)
  · subst k; exact ⟨tree_p13,case_p13⟩
  by_cases h_p14 : k = (14 : Int)
  · subst k; exact ⟨tree_p14,case_p14⟩
  by_cases h_p15 : k = (15 : Int)
  · subst k; exact ⟨tree_p15,case_p15⟩
  by_cases h_p16 : k = (16 : Int)
  · subst k; exact ⟨tree_p16,case_p16⟩
  omega
theorem noncentral (s : ℤ → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3) (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d)
    (bans : ArmWindows profile (fun z => (s z).val)) (k : ℤ) (hk : k ≠ 0) :
    ((s k).val : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ (profile.cap : ℝ) := by
  apply Berstein.DirectionalGuard.noncentral profile 16 _ tree_plus tree_minus case_plus case_minus
    (fun k a b c => near_cases k (by simpa using a) (by simpa using b) c) s hs fixed bans k hk
  norm_num [profile,p,p0,p1]
#print axioms noncentral
end Berstein.R39Guard.C3
