import SecondCases0
import SecondCases1
import SecondCases2
import SecondCases3
import SecondCases4
import SecondCases5
import SecondCases6
import SecondCases7
import SecondCases8
import SecondCases9
namespace Berstein.SecondGuard
open Berstein.GuardCases Berstein.GuardTree Berstein.OutwardGuard
set_option maxRecDepth 9000
set_option maxHeartbeats 0
theorem near_sharp_cases (k : Int) (hn : -24 ≤ k) (hp : k ≤ 24) (hne : k ≠ 0) :
    ∃ enc, validate (reject profile (some k)) enc = true := by
  by_cases h_m24 : k = (-24 : Int)
  · subst k; exact ⟨sharpTree_m24,sharpCase_m24⟩
  by_cases h_m23 : k = (-23 : Int)
  · subst k; exact ⟨sharpTree_m23,sharpCase_m23⟩
  by_cases h_m22 : k = (-22 : Int)
  · subst k; exact ⟨sharpTree_m22,sharpCase_m22⟩
  by_cases h_m21 : k = (-21 : Int)
  · subst k; exact ⟨sharpTree_m21,sharpCase_m21⟩
  by_cases h_m20 : k = (-20 : Int)
  · subst k; exact ⟨sharpTree_m20,sharpCase_m20⟩
  by_cases h_m19 : k = (-19 : Int)
  · subst k; exact ⟨sharpTree_m19,sharpCase_m19⟩
  by_cases h_m18 : k = (-18 : Int)
  · subst k; exact ⟨sharpTree_m18,sharpCase_m18⟩
  by_cases h_m17 : k = (-17 : Int)
  · subst k; exact ⟨sharpTree_m17,sharpCase_m17⟩
  by_cases h_m16 : k = (-16 : Int)
  · subst k; exact ⟨sharpTree_m16,sharpCase_m16⟩
  by_cases h_m15 : k = (-15 : Int)
  · subst k; exact ⟨sharpTree_m15,sharpCase_m15⟩
  by_cases h_m14 : k = (-14 : Int)
  · subst k; exact ⟨sharpTree_m14,sharpCase_m14⟩
  by_cases h_m13 : k = (-13 : Int)
  · subst k; exact ⟨sharpTree_m13,sharpCase_m13⟩
  by_cases h_m12 : k = (-12 : Int)
  · subst k; exact ⟨sharpTree_m12,sharpCase_m12⟩
  by_cases h_m11 : k = (-11 : Int)
  · subst k; exact ⟨sharpTree_m11,sharpCase_m11⟩
  by_cases h_m10 : k = (-10 : Int)
  · subst k; exact ⟨sharpTree_m10,sharpCase_m10⟩
  by_cases h_m9 : k = (-9 : Int)
  · subst k; exact ⟨sharpTree_m9,sharpCase_m9⟩
  by_cases h_m8 : k = (-8 : Int)
  · subst k; exact ⟨sharpTree_m8,sharpCase_m8⟩
  by_cases h_m7 : k = (-7 : Int)
  · subst k; exact ⟨sharpTree_m7,sharpCase_m7⟩
  by_cases h_m6 : k = (-6 : Int)
  · subst k; exact ⟨sharpTree_m6,sharpCase_m6⟩
  by_cases h_m5 : k = (-5 : Int)
  · subst k; exact ⟨sharpTree_m5,sharpCase_m5⟩
  by_cases h_m4 : k = (-4 : Int)
  · subst k; exact ⟨sharpTree_m4,sharpCase_m4⟩
  by_cases h_m3 : k = (-3 : Int)
  · subst k; exact ⟨sharpTree_m3,sharpCase_m3⟩
  by_cases h_m2 : k = (-2 : Int)
  · subst k; exact ⟨sharpTree_m2,sharpCase_m2⟩
  by_cases h_m1 : k = (-1 : Int)
  · subst k; exact ⟨sharpTree_m1,sharpCase_m1⟩
  by_cases h_p1 : k = (1 : Int)
  · subst k; exact ⟨sharpTree_p1,sharpCase_p1⟩
  by_cases h_p2 : k = (2 : Int)
  · subst k; exact ⟨sharpTree_p2,sharpCase_p2⟩
  by_cases h_p3 : k = (3 : Int)
  · subst k; exact ⟨sharpTree_p3,sharpCase_p3⟩
  by_cases h_p4 : k = (4 : Int)
  · subst k; exact ⟨sharpTree_p4,sharpCase_p4⟩
  by_cases h_p5 : k = (5 : Int)
  · subst k; exact ⟨sharpTree_p5,sharpCase_p5⟩
  by_cases h_p6 : k = (6 : Int)
  · subst k; exact ⟨sharpTree_p6,sharpCase_p6⟩
  by_cases h_p7 : k = (7 : Int)
  · subst k; exact ⟨sharpTree_p7,sharpCase_p7⟩
  by_cases h_p8 : k = (8 : Int)
  · subst k; exact ⟨sharpTree_p8,sharpCase_p8⟩
  by_cases h_p9 : k = (9 : Int)
  · subst k; exact ⟨sharpTree_p9,sharpCase_p9⟩
  by_cases h_p10 : k = (10 : Int)
  · subst k; exact ⟨sharpTree_p10,sharpCase_p10⟩
  by_cases h_p11 : k = (11 : Int)
  · subst k; exact ⟨sharpTree_p11,sharpCase_p11⟩
  by_cases h_p12 : k = (12 : Int)
  · subst k; exact ⟨sharpTree_p12,sharpCase_p12⟩
  by_cases h_p13 : k = (13 : Int)
  · subst k; exact ⟨sharpTree_p13,sharpCase_p13⟩
  by_cases h_p14 : k = (14 : Int)
  · subst k; exact ⟨sharpTree_p14,sharpCase_p14⟩
  by_cases h_p15 : k = (15 : Int)
  · subst k; exact ⟨sharpTree_p15,sharpCase_p15⟩
  by_cases h_p16 : k = (16 : Int)
  · subst k; exact ⟨sharpTree_p16,sharpCase_p16⟩
  by_cases h_p17 : k = (17 : Int)
  · subst k; exact ⟨sharpTree_p17,sharpCase_p17⟩
  by_cases h_p18 : k = (18 : Int)
  · subst k; exact ⟨sharpTree_p18,sharpCase_p18⟩
  by_cases h_p19 : k = (19 : Int)
  · subst k; exact ⟨sharpTree_p19,sharpCase_p19⟩
  by_cases h_p20 : k = (20 : Int)
  · subst k; exact ⟨sharpTree_p20,sharpCase_p20⟩
  by_cases h_p21 : k = (21 : Int)
  · subst k; exact ⟨sharpTree_p21,sharpCase_p21⟩
  by_cases h_p22 : k = (22 : Int)
  · subst k; exact ⟨sharpTree_p22,sharpCase_p22⟩
  by_cases h_p23 : k = (23 : Int)
  · subst k; exact ⟨sharpTree_p23,sharpCase_p23⟩
  by_cases h_p24 : k = (24 : Int)
  · subst k; exact ⟨sharpTree_p24,sharpCase_p24⟩
  omega
end Berstein.SecondGuard
