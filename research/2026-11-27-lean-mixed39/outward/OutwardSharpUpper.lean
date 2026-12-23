import OutwardSharpArms
import OutwardSharpCases

namespace Berstein.OutwardGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.PeriodicLabels Berstein.Pad20

theorem rational_test_le_exact : (testFloor : ℝ) ≤ largerException := by
  have h₀ : (testFloor : ℝ) ≤ ((3 + (bounds60 largerLabel).lo +
      (bounds60 commonLabel).lo : ℚ) : ℝ) := by
    apply Rat.cast_le.mpr
    have e : testFloor = (43734767033560412904/10^19 : ℚ) := by norm_num [testFloor]
    rw [e]
    exact exact_bounds.2.1
  have h₁ := bounds60_sound largerLabel (by decide +kernel) (by decide +kernel)
  have h₂ := bounds60_sound commonLabel (by decide +kernel) (by decide +kernel)
  push_cast at h₀
  unfold largerException
  linarith [h₁.1,h₂.1]

theorem near_sharp_cases (k : Int) (hn : -18 ≤ k) (hp : k ≤ 18) (hne : k ≠ 0) :
    ∃ enc, validate (reject profile (some k)) enc = true := by
  by_cases h1 : k = (-18 : Int)
  · subst k; exact ⟨sharpTree_m18,sharpCase_m18⟩
  by_cases h2 : k = (-17 : Int)
  · subst k; exact ⟨sharpTree_m17,sharpCase_m17⟩
  by_cases h3 : k = (-16 : Int)
  · subst k; exact ⟨sharpTree_m16,sharpCase_m16⟩
  by_cases h4 : k = (-15 : Int)
  · subst k; exact ⟨sharpTree_m15,sharpCase_m15⟩
  by_cases h5 : k = (-14 : Int)
  · subst k; exact ⟨sharpTree_m14,sharpCase_m14⟩
  by_cases h6 : k = (-13 : Int)
  · subst k; exact ⟨sharpTree_m13,sharpCase_m13⟩
  by_cases h7 : k = (-12 : Int)
  · subst k; exact ⟨sharpTree_m12,sharpCase_m12⟩
  by_cases h8 : k = (-11 : Int)
  · subst k; exact ⟨sharpTree_m11,sharpCase_m11⟩
  by_cases h9 : k = (-10 : Int)
  · subst k; exact ⟨sharpTree_m10,sharpCase_m10⟩
  by_cases h10 : k = (-9 : Int)
  · subst k; exact ⟨sharpTree_m9,sharpCase_m9⟩
  by_cases h11 : k = (-8 : Int)
  · subst k; exact ⟨sharpTree_m8,sharpCase_m8⟩
  by_cases h12 : k = (-7 : Int)
  · subst k; exact ⟨sharpTree_m7,sharpCase_m7⟩
  by_cases h13 : k = (-6 : Int)
  · subst k; exact ⟨sharpTree_m6,sharpCase_m6⟩
  by_cases h14 : k = (-5 : Int)
  · subst k; exact ⟨sharpTree_m5,sharpCase_m5⟩
  by_cases h15 : k = (-4 : Int)
  · subst k; exact ⟨sharpTree_m4,sharpCase_m4⟩
  by_cases h16 : k = (-3 : Int)
  · subst k; exact ⟨sharpTree_m3,sharpCase_m3⟩
  by_cases h17 : k = (-2 : Int)
  · subst k; exact ⟨sharpTree_m2,sharpCase_m2⟩
  by_cases h18 : k = (-1 : Int)
  · subst k; exact ⟨sharpTree_m1,sharpCase_m1⟩
  by_cases h20 : k = (1 : Int)
  · subst k; exact ⟨sharpTree_p1,sharpCase_p1⟩
  by_cases h21 : k = (2 : Int)
  · subst k; exact ⟨sharpTree_p2,sharpCase_p2⟩
  by_cases h22 : k = (3 : Int)
  · subst k; exact ⟨sharpTree_p3,sharpCase_p3⟩
  by_cases h23 : k = (4 : Int)
  · subst k; exact ⟨sharpTree_p4,sharpCase_p4⟩
  by_cases h24 : k = (5 : Int)
  · subst k; exact ⟨sharpTree_p5,sharpCase_p5⟩
  by_cases h25 : k = (6 : Int)
  · subst k; exact ⟨sharpTree_p6,sharpCase_p6⟩
  by_cases h26 : k = (7 : Int)
  · subst k; exact ⟨sharpTree_p7,sharpCase_p7⟩
  by_cases h27 : k = (8 : Int)
  · subst k; exact ⟨sharpTree_p8,sharpCase_p8⟩
  by_cases h28 : k = (9 : Int)
  · subst k; exact ⟨sharpTree_p9,sharpCase_p9⟩
  by_cases h29 : k = (10 : Int)
  · subst k; exact ⟨sharpTree_p10,sharpCase_p10⟩
  by_cases h30 : k = (11 : Int)
  · subst k; exact ⟨sharpTree_p11,sharpCase_p11⟩
  by_cases h31 : k = (12 : Int)
  · subst k; exact ⟨sharpTree_p12,sharpCase_p12⟩
  by_cases h32 : k = (13 : Int)
  · subst k; exact ⟨sharpTree_p13,sharpCase_p13⟩
  by_cases h33 : k = (14 : Int)
  · subst k; exact ⟨sharpTree_p14,sharpCase_p14⟩
  by_cases h34 : k = (15 : Int)
  · subst k; exact ⟨sharpTree_p15,sharpCase_p15⟩
  by_cases h35 : k = (16 : Int)
  · subst k; exact ⟨sharpTree_p16,sharpCase_p16⟩
  by_cases h36 : k = (17 : Int)
  · subst k; exact ⟨sharpTree_p17,sharpCase_p17⟩
  by_cases h37 : k = (18 : Int)
  · subst k; exact ⟨sharpTree_p18,sharpCase_p18⟩
  omega

theorem noncentral_sharper (s : Int → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3)
    (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d)
    (bans : ArmWindows profile (fun z ↦ (s z).val)) (k : Int) (hne : k ≠ 0) :
    ((s k).val : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤
      largerException := by
  by_cases hc : (s k).val = 3
  · rw [hc]
    change (3 : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ _
    have eq₁ : exceptionL₁ = pref (digit smallerLabel) 18 := by decide +kernel
    have eq₂ : exceptionL₂ = pref (digit largerLabel) 18 := by decide +kernel
    have eqR : exceptionR = pref (digit commonLabel) 18 := by decide +kernel
    by_cases hp : 18 < k
    · have legal (i : Nat) (hi : i ≤ 18) (j : Nat) (_hj : j ≤ 18) :
        reject (orientation false) none (pref (outwardLeft s k) i) (pref (outwardRight s k) j) = false := by
        change hasBan profile (wordOf (pref (outwardLeft s k) i) (pref (outwardRight s k) j)) = false
        rw [wordOf_stream s k i j hc]
        apply (noBan_iff _ _).2
        apply avoids_window
        intro z b h₀ _ hmem
        exact bans.2 z b hmem (by omega)
      rcases bulk_classify false _ sharpCase_plusBulk (outwardLeft s k) (outwardRight s k)
        (fun _ => hs _) (fun _ => hs _) legal with h | h
      · exact h.trans rational_test_le_exact
      · simp only [exceptional,exceptionalForward,Bool.or_eq_true,decide_eq_true_eq] at h
        rcases h with ⟨l,r⟩ | ⟨l,r⟩
        · have L := bound_pos_inward s k hp hs fixed bans smallerLabel
            (by decide +kernel) smaller_left_greedy smaller_no_23121 (l.trans eq₁)
          have R := bound_pos_outward s k (by omega) hs bans (r.trans eqR)
          exact (add_le_add (add_le_add le_rfl L) R).trans exception_order.le
        · have L := bound_pos_inward s k hp hs fixed bans largerLabel
            (by decide +kernel) larger_left_greedy larger_no_23121 (l.trans eq₂)
          have R := bound_pos_outward s k (by omega) hs bans (r.trans eqR)
          exact add_le_add (add_le_add le_rfl L) R
    by_cases hn : k < -18
    · have legal (i : Nat) (_hi : i ≤ 18) (j : Nat) (hj : j ≤ 18) :
        reject (orientation true) none (pref (outwardLeft s k) i) (pref (outwardRight s k) j) = false := by
        change hasBan (reversed profile) (wordOf (pref (outwardLeft s k) i) (pref (outwardRight s k) j)) = false
        rw [wordOf_stream s k i j hc]
        apply (noBan_iff _ _).2
        apply avoids_window
        intro z b _ h₀ hmem
        exact bans.1 z b hmem (by omega)
      rcases bulk_classify true _ sharpCase_minusBulk (outwardLeft s k) (outwardRight s k)
        (fun _ => hs _) (fun _ => hs _) legal with h | h
      · exact h.trans rational_test_le_exact
      · simp only [exceptional,exceptionalForward,Bool.or_eq_true,decide_eq_true_eq] at h
        rcases h with ⟨r,l⟩ | ⟨r,l⟩
        · have L := bound_neg_outward s k (by omega) hs bans (l.trans eqR)
          have R := bound_neg_inward s k hn hs fixed bans smallerLabel
            (by decide +kernel) smaller_left_greedy smaller_no_33 (r.trans eq₁)
          have H := exception_order
          unfold smallerException at H
          linarith [H]
        · have L := bound_neg_outward s k (by omega) hs bans (l.trans eqR)
          have R := bound_neg_inward s k hn hs fixed bans largerLabel
            (by decide +kernel) larger_left_greedy larger_no_33 (r.trans eq₂)
          unfold largerException
          linarith
    · obtain ⟨enc,ok⟩ := near_sharp_cases k (by omega) (by omega) hne
      apply le_trans (validate_sound _ _ ok (outwardLeft s k) (outwardRight s k)
        (fun _ => hs _) (fun _ => hs _) ?_) rational_test_le_exact
      intro i _ j _
      apply reject_of_window _ (fun z => (s z).val) _ _ _ _ fixed bans
      rw [length_word,prefix_length]
      exact wordOf_stream s k i j hc
  · have h₂ : (s k).val ≤ 2 := by have := hs k; omega
    have h₂R : ((s k).val : ℝ) ≤ 2 := by exact_mod_cast h₂
    have L := (Berstein.UnrestrictedTail.ternaryTail_mem (outwardLeft s k) (fun _ => hs _)).2
    have R := (Berstein.UnrestrictedTail.ternaryTail_mem (outwardRight s k) (fun _ => hs _)).2
    refine le_trans ?_ rational_test_le_exact
    norm_num [testFloor]
    linarith

#print axioms rational_test_le_exact
#print axioms near_sharp_cases
#print axioms noncentral_sharper
end Berstein.OutwardGuard
