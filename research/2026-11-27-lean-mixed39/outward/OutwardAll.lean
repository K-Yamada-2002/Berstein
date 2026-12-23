import OutwardCases
namespace Berstein.OutwardGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
set_option maxRecDepth 6000

theorem length_word (u v : Nat → PartialQuotient) (i j : Nat) :
    (wordOf (pref u i) (pref v j)).length = i+1+j := by
  simp [wordOf]; omega

theorem near_value (p : Profile) (k : Int) (enc : String)
    (h : checked p 20 (some k) enc = true) (s : Int → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3) (center : (s k).val = 3)
    (fixed : ∀ z d, rootAt p z = some d → (s z).val = d)
    (bans : ArmWindows p (fun z ↦ (s z).val)) :
    (3 : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ (p.cap : ℝ) := by
  apply checked_sound p 20 (some k) enc h _ _ (fun _ ↦ hs _) (fun _ ↦ hs _)
  intro i _ j _
  apply reject_of_window _ (fun z ↦ (s z).val) _ _ _ _ fixed bans
  rw [length_word,prefix_length]
  exact wordOf_stream s k i j center

theorem bulk_value (p : Profile) (k : Int) (enc : String)
    (h : checked p 20 none enc = true) (s : Int → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3) (center : (s k).val = 3)
    (legal : ∀ (i j : Nat), i ≤ 20 → j ≤ 20 →
      Avoids p (window (fun z ↦ (s z).val) (k-i) (i+1+j))) :
    (3 : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ (p.cap : ℝ) := by
  apply checked_sound p 20 none enc h _ _ (fun _ ↦ hs _) (fun _ ↦ hs _)
  intro i hi j hj
  change hasBan p (wordOf (pref (outwardLeft s k) i) (pref (outwardRight s k) j)) = false
  rw [wordOf_stream s k i j center]
  exact (noBan_iff _ _).2 (legal i j hi hj)

set_option maxHeartbeats 1200000 in
theorem near_cases (k : Int) (hn : -20 ≤ k) (hp : k ≤ 20) (hz : k ≠ 0) :
    ∃ enc, checked profile 20 (some k) enc = true := by
  by_cases hkm20 : k = (-20 : Int)
  · subst k; exact ⟨tree_m20,case_m20⟩
  by_cases hkm19 : k = (-19 : Int)
  · subst k; exact ⟨tree_m19,case_m19⟩
  by_cases hkm18 : k = (-18 : Int)
  · subst k; exact ⟨tree_m18,case_m18⟩
  by_cases hkm17 : k = (-17 : Int)
  · subst k; exact ⟨tree_m17,case_m17⟩
  by_cases hkm16 : k = (-16 : Int)
  · subst k; exact ⟨tree_m16,case_m16⟩
  by_cases hkm15 : k = (-15 : Int)
  · subst k; exact ⟨tree_m15,case_m15⟩
  by_cases hkm14 : k = (-14 : Int)
  · subst k; exact ⟨tree_m14,case_m14⟩
  by_cases hkm13 : k = (-13 : Int)
  · subst k; exact ⟨tree_m13,case_m13⟩
  by_cases hkm12 : k = (-12 : Int)
  · subst k; exact ⟨tree_m12,case_m12⟩
  by_cases hkm11 : k = (-11 : Int)
  · subst k; exact ⟨tree_m11,case_m11⟩
  by_cases hkm10 : k = (-10 : Int)
  · subst k; exact ⟨tree_m10,case_m10⟩
  by_cases hkm9 : k = (-9 : Int)
  · subst k; exact ⟨tree_m9,case_m9⟩
  by_cases hkm8 : k = (-8 : Int)
  · subst k; exact ⟨tree_m8,case_m8⟩
  by_cases hkm7 : k = (-7 : Int)
  · subst k; exact ⟨tree_m7,case_m7⟩
  by_cases hkm6 : k = (-6 : Int)
  · subst k; exact ⟨tree_m6,case_m6⟩
  by_cases hkm5 : k = (-5 : Int)
  · subst k; exact ⟨tree_m5,case_m5⟩
  by_cases hkm4 : k = (-4 : Int)
  · subst k; exact ⟨tree_m4,case_m4⟩
  by_cases hkm3 : k = (-3 : Int)
  · subst k; exact ⟨tree_m3,case_m3⟩
  by_cases hkm2 : k = (-2 : Int)
  · subst k; exact ⟨tree_m2,case_m2⟩
  by_cases hkm1 : k = (-1 : Int)
  · subst k; exact ⟨tree_m1,case_m1⟩
  by_cases hkp1 : k = (1 : Int)
  · subst k; exact ⟨tree_p1,case_p1⟩
  by_cases hkp2 : k = (2 : Int)
  · subst k; exact ⟨tree_p2,case_p2⟩
  by_cases hkp3 : k = (3 : Int)
  · subst k; exact ⟨tree_p3,case_p3⟩
  by_cases hkp4 : k = (4 : Int)
  · subst k; exact ⟨tree_p4,case_p4⟩
  by_cases hkp5 : k = (5 : Int)
  · subst k; exact ⟨tree_p5,case_p5⟩
  by_cases hkp6 : k = (6 : Int)
  · subst k; exact ⟨tree_p6,case_p6⟩
  by_cases hkp7 : k = (7 : Int)
  · subst k; exact ⟨tree_p7,case_p7⟩
  by_cases hkp8 : k = (8 : Int)
  · subst k; exact ⟨tree_p8,case_p8⟩
  by_cases hkp9 : k = (9 : Int)
  · subst k; exact ⟨tree_p9,case_p9⟩
  by_cases hkp10 : k = (10 : Int)
  · subst k; exact ⟨tree_p10,case_p10⟩
  by_cases hkp11 : k = (11 : Int)
  · subst k; exact ⟨tree_p11,case_p11⟩
  by_cases hkp12 : k = (12 : Int)
  · subst k; exact ⟨tree_p12,case_p12⟩
  by_cases hkp13 : k = (13 : Int)
  · subst k; exact ⟨tree_p13,case_p13⟩
  by_cases hkp14 : k = (14 : Int)
  · subst k; exact ⟨tree_p14,case_p14⟩
  by_cases hkp15 : k = (15 : Int)
  · subst k; exact ⟨tree_p15,case_p15⟩
  by_cases hkp16 : k = (16 : Int)
  · subst k; exact ⟨tree_p16,case_p16⟩
  by_cases hkp17 : k = (17 : Int)
  · subst k; exact ⟨tree_p17,case_p17⟩
  by_cases hkp18 : k = (18 : Int)
  · subst k; exact ⟨tree_p18,case_p18⟩
  by_cases hkp19 : k = (19 : Int)
  · subst k; exact ⟨tree_p19,case_p19⟩
  by_cases hkp20 : k = (20 : Int)
  · subst k; exact ⟨tree_p20,case_p20⟩
  exfalso; omega

theorem noncentral_bound (s : Int → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3)
    (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d)
    (bans : ArmWindows profile (fun z ↦ (s z).val)) :
    ∀ k : Int, k ≠ 0 →
      ((s k).val : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ (profile.cap : ℝ) := by
  intro k hk
  by_cases hc : (s k).val = 3
  · rw [hc]
    by_cases hleft : k < -20
    · apply bulk_value (reversed profile) k tree_minusBulk case_minusBulk s hs hc
      intro i j hi hj
      apply avoids_window
      intro z w hlo hhi hw
      exact bans.1 z w hw (by omega)
    by_cases hright : 20 < k
    · apply bulk_value profile k tree_plusBulk case_plusBulk s hs hc
      intro i j hi hj
      apply avoids_window
      intro z w hlo hhi hw
      exact bans.2 z w hw (by omega)
    obtain ⟨enc,he⟩ := near_cases k (by omega) (by omega) hk
    exact near_value _ k enc he s hs hc fixed bans
  · have hsmall : (s k).val ≤ 2 := by have := hs k; omega
    have hsmallR : ((s k).val : ℝ) ≤ 2 := by exact_mod_cast hsmall
    have hL := (Berstein.UnrestrictedTail.ternaryTail_mem (outwardLeft s k) (fun _ ↦ hs _)).2
    have hR := (Berstein.UnrestrictedTail.ternaryTail_mem (outwardRight s k) (fun _ ↦ hs _)).2
    have hn : (18 / 5 : ℚ) ≤ profile.cap := by decide +kernel
    have hcap : (((18 / 5 : ℚ) : ℝ)) ≤ (profile.cap : ℝ) := by exact_mod_cast hn
    push_cast at hcap
    linarith

#print axioms noncentral_bound
end Berstein.OutwardGuard
