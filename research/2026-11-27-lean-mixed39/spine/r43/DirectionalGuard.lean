import OutwardRooted

namespace Berstein.DirectionalGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
set_option maxHeartbeats 1200000

/-- Lift a finite directional guard without assuming anything about a window
that straddles the mark beyond the legal segments inside each arm. -/
theorem noncentral (profile : Profile) (radius : Nat)
    (capLow : (18/5 : ℝ) ≤ (profile.cap : ℝ))
    (plus minus : String)
    (case_plusBulk : checked profile radius none plus = true)
    (case_minusBulk : checked (reversed profile) radius none minus = true)
    (near_cases : ∀ k : Int, -(radius : Int) ≤ k → k ≤ (radius : Int) →
      k ≠ 0 → ∃ enc, checked profile radius (some k) enc = true)
    (s : ℤ → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3) (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d)
    (bans : ArmWindows profile (fun z => (s z).val)) (k : ℤ) (hk : k ≠ 0) :
    ((s k).val : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤
      (profile.cap : ℝ) := by
  by_cases hc : (s k).val = 3
  · rw [hc]
    change (3 : ℝ) + value 0 (outwardLeft s k) + value 0 (outwardRight s k) ≤ _
    by_cases H : k < -(radius : Int)
    · apply checked_sound (reversed profile) radius none minus case_minusBulk _
        _ (fun _ => hs _) (fun _ => hs _)
      intro i hi j hj
      change hasBan _ (wordOf (pref (outwardLeft s k) i) (pref (outwardRight s k) j)) = false
      rw [wordOf_stream s k i j hc]
      apply (noBan_iff _ _).2
      apply avoids_window
      intro z b _ hz hb
      exact bans.1 z b hb (by omega)
    by_cases H' : (radius : Int) < k
    · apply checked_sound profile radius none plus case_plusBulk _
        _ (fun _ => hs _) (fun _ => hs _)
      intro i hi j hj
      change hasBan profile (wordOf (pref (outwardLeft s k) i) (pref (outwardRight s k) j)) = false
      rw [wordOf_stream s k i j hc]
      apply (noBan_iff _ _).2
      apply avoids_window
      intro z b hz _ hb
      exact bans.2 z b hb (by omega)
    · obtain ⟨enc,ok⟩ := near_cases k (by omega) (by omega) hk
      apply checked_sound profile radius (some k) enc ok _
        _ (fun _ => hs _) (fun _ => hs _)
      intro i _ j _
      apply reject_of_window _ (fun z => (s z).val) _ _ _ _ fixed bans
      rw [length_word,prefix_length]
      exact wordOf_stream s k i j hc
  · have h₂ : (s k).val ≤ 2 := by have := hs k; omega
    have h₂R : ((s k).val : ℝ) ≤ 2 := by exact_mod_cast h₂
    have L := (Berstein.UnrestrictedTail.ternaryTail_mem (outwardLeft s k) (fun _ => hs _)).2
    have R := (Berstein.UnrestrictedTail.ternaryTail_mem (outwardRight s k) (fun _ => hs _)).2
    norm_num at L R
    linarith

#print axioms noncentral
end Berstein.DirectionalGuard
