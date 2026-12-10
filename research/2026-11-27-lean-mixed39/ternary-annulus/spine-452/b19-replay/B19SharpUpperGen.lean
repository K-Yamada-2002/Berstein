import B19SharpArmsGen
import B19SharpBulk
import B19SharpValue

namespace Berstein.B19Sharp
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
open Berstein.PeriodicLabels Berstein.Pad20
set_option maxHeartbeats 0

structure GuardInputs : Prop where
  inward : SecondGuard.greedyReceipt (reversed profile) inwardLabel = true
  outward : SecondGuard.greedyReceipt profile commonLabel = true
  near : ∀ k : ℤ, -32 ≤ k → k ≤ 32 → k ≠ 0 → ∃ t, validate (pointBad k) t = true

theorem finish (inputs : GuardInputs) (s : ℤ → PartialQuotient) (hs : ∀ z, (s z).val ≤ 3)
    (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d)
    (bans : ArmWindows profile (fun z => (s z).val)) (k : ℤ) (use : Bool)
    (far : use = true → k < -24 ∨ 24 < k)
    (h : (3 : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ (testFloor : ℝ) ∨
      (use = true ∧ exceptional (decide (k < 0)) (pref (outwardLeft s k) 24)
        (pref (outwardRight s k) 24) = true)) :
    (3 : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ peak := by
  rcases h with h | ⟨a,b⟩
  · exact h.trans test_le_peak
  rcases far a with hk | hk
  · have he : decide (k < 0) = true := decide_eq_true (by omega)
    rw [he] at b
    have ⟨l,r⟩ := exception_words true _ _ b
    have L := bound_neg_outward s k (by omega) hs bans inputs.outward l
    have R := bound_neg_inward s k hk hs fixed bans inwardLabel
      (by decide +kernel) inputs.inward inward_no_33 r
    unfold peak
    linarith
  · have he : decide (k < 0) = false := decide_eq_false (by omega)
    rw [he] at b
    have ⟨l,r⟩ := exception_words false _ _ b
    have L := bound_pos_inward s k hk hs fixed bans inwardLabel
      (by decide +kernel) inputs.inward inward_no_23121 l
    have R := bound_pos_outward s k (by omega) hs bans inputs.outward r
    unfold peak
    linarith

theorem noncentral (inputs : GuardInputs) (s : ℤ → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3)
    (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d)
    (bans : ArmWindows profile (fun z => (s z).val)) (k : ℤ) (hk : k ≠ 0) :
    ((s k).val : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ peak := by
  by_cases hc : (s k).val = 3
  · rw [hc]
    change (3 : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ _
    by_cases hp : 32 < k
    · apply finish inputs s hs fixed bans k true (fun _ => Or.inr (by omega))
      have he : decide (k < 0) = false := decide_eq_false (by omega)
      rw [he]
      apply classify (reject (oriented false) none) true false fw
        fwOK _ _ (fun _ => hs _) (fun _ => hs _)
      intro i hi j _
      change hasBan profile (wordOf (pref (outwardLeft s k) i) (pref (outwardRight s k) j)) = false
      rw [wordOf_stream s k i j hc]
      apply (noBan_iff _ _).2
      apply avoids_window
      intro z b hz _ hb
      exact bans.2 z b hb (by omega)
    by_cases hn : k < -32
    · apply finish inputs s hs fixed bans k true (fun _ => Or.inl (by omega))
      have he : decide (k < 0) = true := decide_eq_true (by omega)
      rw [he]
      apply classify (reject (oriented true) none) true true bw
        bwOK _ _ (fun _ => hs _) (fun _ => hs _)
      intro i _ j hj
      change hasBan (reversed profile) (wordOf (pref (outwardLeft s k) i) (pref (outwardRight s k) j)) = false
      rw [wordOf_stream s k i j hc]
      apply (noBan_iff _ _).2
      apply avoids_window
      intro z b _ hz hb
      exact bans.1 z b hb (by omega)
    · obtain ⟨t,ht⟩ := inputs.near k (by omega) (by omega) hk
      apply finish inputs s hs fixed bans k (decide (k < -24 ∨ 24 < k)) of_decide_eq_true
      apply classify (reject testProfile (some k)) _ _ t ht _ _ (fun _ => hs _) (fun _ => hs _)
      intro i _ j _
      apply reject_of_window _ (fun z => (s z).val) _ _ _ _ fixed bans
      rw [length_word,prefix_length]
      exact wordOf_stream s k i j hc
  · have h₂ : (s k).val ≤ 2 := by have := hs k; omega
    have h₂R : ((s k).val : ℝ) ≤ 2 := by exact_mod_cast h₂
    have L := (Berstein.UnrestrictedTail.ternaryTail_mem (outwardLeft s k) (fun _ => hs _)).2
    have R := (Berstein.UnrestrictedTail.ternaryTail_mem (outwardRight s k) (fun _ => hs _)).2
    refine le_trans ?_ test_le_peak
    norm_num [testFloor] at L R ⊢
    linarith

#print axioms noncentral
end Berstein.B19Sharp
