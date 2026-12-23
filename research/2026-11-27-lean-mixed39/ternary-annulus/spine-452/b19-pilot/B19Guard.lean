import B19GuardPart00
import B19GuardPart01
import B19GuardPart02
import B19GuardPart03
import B19GuardPart04
import B19GuardPart05
import B19GuardPart06
import B19GuardPart07
import B19GuardPart08
import B19GuardPart09
import B19GuardPart10
namespace Berstein.B19Guard
open Berstein.OutwardGuard Berstein.GuardCases Berstein.GuardTree
set_option maxHeartbeats 0
set_option maxRecDepth 8000
open HallRay.ContinuedFraction
theorem near (k : ℤ) (lo : -22 ≤ k) (hi : k ≤ 22) (nz : k ≠ 0) :
    ∃ t, checked profile 22 (some k) t = true := by
  by_cases e : k = (-22 : ℤ)
  · subst k; exact ⟨treem22,okm22⟩
  by_cases e : k = (-21 : ℤ)
  · subst k; exact ⟨treem21,okm21⟩
  by_cases e : k = (-20 : ℤ)
  · subst k; exact ⟨treem20,okm20⟩
  by_cases e : k = (-19 : ℤ)
  · subst k; exact ⟨treem19,okm19⟩
  by_cases e : k = (-18 : ℤ)
  · subst k; exact ⟨treem18,okm18⟩
  by_cases e : k = (-17 : ℤ)
  · subst k; exact ⟨treem17,okm17⟩
  by_cases e : k = (-16 : ℤ)
  · subst k; exact ⟨treem16,okm16⟩
  by_cases e : k = (-15 : ℤ)
  · subst k; exact ⟨treem15,okm15⟩
  by_cases e : k = (-14 : ℤ)
  · subst k; exact ⟨treem14,okm14⟩
  by_cases e : k = (-13 : ℤ)
  · subst k; exact ⟨treem13,okm13⟩
  by_cases e : k = (-12 : ℤ)
  · subst k; exact ⟨treem12,okm12⟩
  by_cases e : k = (-11 : ℤ)
  · subst k; exact ⟨treem11,okm11⟩
  by_cases e : k = (-10 : ℤ)
  · subst k; exact ⟨treem10,okm10⟩
  by_cases e : k = (-9 : ℤ)
  · subst k; exact ⟨treem9,okm9⟩
  by_cases e : k = (-8 : ℤ)
  · subst k; exact ⟨treem8,okm8⟩
  by_cases e : k = (-7 : ℤ)
  · subst k; exact ⟨treem7,okm7⟩
  by_cases e : k = (-6 : ℤ)
  · subst k; exact ⟨treem6,okm6⟩
  by_cases e : k = (-5 : ℤ)
  · subst k; exact ⟨treem5,okm5⟩
  by_cases e : k = (-4 : ℤ)
  · subst k; exact ⟨treem4,okm4⟩
  by_cases e : k = (-3 : ℤ)
  · subst k; exact ⟨treem3,okm3⟩
  by_cases e : k = (-2 : ℤ)
  · subst k; exact ⟨treem2,okm2⟩
  by_cases e : k = (-1 : ℤ)
  · subst k; exact ⟨treem1,okm1⟩
  by_cases e : k = (1 : ℤ)
  · subst k; exact ⟨treep1,okp1⟩
  by_cases e : k = (2 : ℤ)
  · subst k; exact ⟨treep2,okp2⟩
  by_cases e : k = (3 : ℤ)
  · subst k; exact ⟨treep3,okp3⟩
  by_cases e : k = (4 : ℤ)
  · subst k; exact ⟨treep4,okp4⟩
  by_cases e : k = (5 : ℤ)
  · subst k; exact ⟨treep5,okp5⟩
  by_cases e : k = (6 : ℤ)
  · subst k; exact ⟨treep6,okp6⟩
  by_cases e : k = (7 : ℤ)
  · subst k; exact ⟨treep7,okp7⟩
  by_cases e : k = (8 : ℤ)
  · subst k; exact ⟨treep8,okp8⟩
  by_cases e : k = (9 : ℤ)
  · subst k; exact ⟨treep9,okp9⟩
  by_cases e : k = (10 : ℤ)
  · subst k; exact ⟨treep10,okp10⟩
  by_cases e : k = (11 : ℤ)
  · subst k; exact ⟨treep11,okp11⟩
  by_cases e : k = (12 : ℤ)
  · subst k; exact ⟨treep12,okp12⟩
  by_cases e : k = (13 : ℤ)
  · subst k; exact ⟨treep13,okp13⟩
  by_cases e : k = (14 : ℤ)
  · subst k; exact ⟨treep14,okp14⟩
  by_cases e : k = (15 : ℤ)
  · subst k; exact ⟨treep15,okp15⟩
  by_cases e : k = (16 : ℤ)
  · subst k; exact ⟨treep16,okp16⟩
  by_cases e : k = (17 : ℤ)
  · subst k; exact ⟨treep17,okp17⟩
  by_cases e : k = (18 : ℤ)
  · subst k; exact ⟨treep18,okp18⟩
  by_cases e : k = (19 : ℤ)
  · subst k; exact ⟨treep19,okp19⟩
  by_cases e : k = (20 : ℤ)
  · subst k; exact ⟨treep20,okp20⟩
  by_cases e : k = (21 : ℤ)
  · subst k; exact ⟨treep21,okp21⟩
  by_cases e : k = (22 : ℤ)
  · subst k; exact ⟨treep22,okp22⟩
  omega

theorem all_other_positions (s : ℤ → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3) (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d)
    (legal : ArmWindows profile (fun z => (s z).val)) (k : ℤ) (hk : k ≠ 0) :
    ((s k).val : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤
    (4373473241263/1000000000000 : ℝ) := by
  have low : (18/5 : ℝ) ≤ (profile.cap : ℝ) := by norm_num [profile]
  simpa [profile] using DirectionalGuard.noncentral profile 22 low far farRev farOK farRevOK
    near s hs fixed legal k hk

#print axioms all_other_positions
end Berstein.B19Guard
