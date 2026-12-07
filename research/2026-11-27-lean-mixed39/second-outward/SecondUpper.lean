import SecondArms
import SecondCases

namespace Berstein.SecondGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
open Berstein.PeriodicLabels Berstein.Pad20

theorem rational_test_le_exact : (testFloor : ℝ) ≤ peakCap := by
  have h₀ : (testFloor : ℝ) ≤ ((3 + (bounds60 inwardLabel).lo +
      (bounds60 commonLabel).lo : ℚ) : ℝ) := by
    apply Rat.cast_le.mpr
    decide +kernel
  have h₁ := bounds60_sound inwardLabel (by decide +kernel) (by decide +kernel)
  have h₂ := bounds60_sound commonLabel (by decide +kernel) (by decide +kernel)
  push_cast at h₀
  unfold peakCap
  linarith [h₁.1,h₂.1]

theorem noncentral_sharper (s : Int → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3)
    (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d)
    (bans : ArmWindows profile (fun z ↦ (s z).val)) (k : Int) (hne : k ≠ 0) :
    ((s k).val : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤
      peakCap := by
  by_cases hc : (s k).val = 3
  · rw [hc]
    change (3 : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ _
    have eqL : exceptionL = pref (digit inwardLabel) 24 := by decide +kernel
    have eqR : exceptionR = pref (digit commonLabel) 24 := by decide +kernel
    by_cases hp : 24 < k
    · have legal (i : Nat) (hi : i ≤ 24) (j : Nat) (_hj : j ≤ 24) :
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
      · obtain ⟨l,r⟩ := of_decide_eq_true h
        have L := bound_pos_inward s k hp hs fixed bans inwardLabel
          (by decide +kernel) inward_greedy inward_no_23121 (l.trans eqL)
        have R := bound_pos_outward s k (by omega) hs bans (r.trans eqR)
        exact add_le_add (add_le_add le_rfl L) R
    by_cases hn : k < -24
    · have legal (i : Nat) (_hi : i ≤ 24) (j : Nat) (hj : j ≤ 24) :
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
      · obtain ⟨r,l⟩ := of_decide_eq_true h
        have L := bound_neg_outward s k (by omega) hs bans (l.trans eqR)
        have R := bound_neg_inward s k hn hs fixed bans inwardLabel
          (by decide +kernel) inward_greedy inward_no_33 (r.trans eqL)
        unfold peakCap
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
end Berstein.SecondGuard
