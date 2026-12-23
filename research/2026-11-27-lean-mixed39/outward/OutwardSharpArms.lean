import OutwardSharpWindows

namespace Berstein.OutwardGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.PeriodicLabels Berstein.Pad20

theorem profile_nonempty : ∀ b ∈ profile.bans, b ≠ [] := by simp [profile]

theorem pos_forward_legal (s : Int → PartialQuotient)
    (h : ArmWindows profile (fun z => (s z).val))
    (k : Int) (hk : 0 < k) (n : ℕ) (hn : 13 ≤ n) :
    Avoids profile (motif (outwardRight s k) (n-13) 14) := by
  rw [trial_forward s k n hn]
  apply avoids_window
  intro z w h₀ _ hw
  exact h.2 z w hw (by omega)

theorem neg_forward_legal (s : Int → PartialQuotient)
    (h : ArmWindows profile (fun z => (s z).val))
    (k : Int) (n : ℕ) (hn : 13 ≤ n) (hbefore : k+(n : Int)+1 < 0) :
    Avoids (reversed profile) (motif (outwardRight s k) (n-13) 14) := by
  rw [trial_forward s k n hn]
  apply avoids_window
  intro z w _ h₀ hw
  exact h.1 z w hw (by omega)

theorem pos_backward_legal (s : Int → PartialQuotient)
    (h : ArmWindows profile (fun z => (s z).val))
    (k : Int) (n : ℕ) (hn : 13 ≤ n) (hbefore : 0 < k-(n : Int)-1) :
    Avoids (reversed profile) (motif (outwardLeft s k) (n-13) 14) := by
  have H : Avoids profile (motif (outwardLeft s k) (n-13) 14).reverse := by
    rw [trial_backward s k n hn]
    apply avoids_window
    intro z w h₀ _ hw
    exact h.2 z w hw (by omega)
  simpa only [List.reverse_reverse] using
    avoids_reverse_direction profile _ profile_nonempty H

theorem neg_backward_legal (s : Int → PartialQuotient)
    (h : ArmWindows profile (fun z => (s z).val))
    (k : Int) (hk : k < 0) (n : ℕ) (hn : 13 ≤ n) :
    Avoids profile (motif (outwardLeft s k) (n-13) 14) := by
  have H : Avoids (reversed profile) (motif (outwardLeft s k) (n-13) 14).reverse := by
    rw [trial_backward s k n hn]
    apply avoids_window
    intro z w _ h₀ hw
    exact h.1 z w hw (by omega)
  simpa only [List.reverse_reverse,double_reverse] using
    avoids_reverse_direction _ _ (reverse_ne _ profile_nonempty) H

theorem mismatch_from_motif (a : Label) (u : ℕ → PartialQuotient) (w : List Nat)
    (hp : 0 < a.per.length)
    (never : neverMotif a w = true)
    (j N : ℕ) (hj : j+w.length ≤ N) (h : motif u j w.length = w) :
    ∃ n < N, u n ≠ digit a n := by
  by_contra! bad
  apply neverMotif_sound a w hp never j
  have eq : motif (digit a) j w.length = motif u j w.length := by
    apply List.map_congr_left
    intro i hi
    have hi' := List.mem_range.mp hi
    rw [bad _ (by omega)]
  exact eq.trans h

theorem pos_inward_motif (s : Int → PartialQuotient) (k : Int) (hk : 18 < k)
    (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d) :
    motif (outwardLeft s k) (k-6).toNat 5 = [2,3,1,2,1] := by
  let j := (k-6).toNat
  have e : (j : Int) = k-6 := Int.toNat_of_nonneg (by omega)
  change motif (outwardLeft s k) j 5 = _
  unfold motif
  rw [show List.range 5 = [0,1,2,3,4] by decide]
  simp only [List.map_cons,List.map_nil,outwardLeft]
  have a₀ : k - ((↑(j+0) : Int)+1) = 5 := by push_cast; omega
  have a₁ : k - ((↑(j+1) : Int)+1) = 4 := by push_cast; omega
  have a₂ : k - ((↑(j+2) : Int)+1) = 3 := by push_cast; omega
  have a₃ : k - ((↑(j+3) : Int)+1) = 2 := by push_cast; omega
  have a₄ : k - ((↑(j+4) : Int)+1) = 1 := by push_cast; omega
  rw [a₀,a₁,a₂,a₃,a₄,fixed 5 2 (by decide),fixed 4 3 (by decide),
    fixed 3 1 (by decide),fixed 2 2 (by decide),fixed 1 1 (by decide)]

theorem neg_inward_motif (s : Int → PartialQuotient) (k : Int) (hk : k < -18)
    (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d) :
    motif (outwardRight s k) (-k-6).toNat 2 = [3,3] := by
  let j := (-k-6).toNat
  have e : (j : Int) = -k-6 := Int.toNat_of_nonneg (by omega)
  change motif (outwardRight s k) j 2 = _
  unfold motif
  rw [show List.range 2 = [0,1] by decide]
  simp only [List.map_cons,List.map_nil,outwardRight]
  have a₀ : k + ((↑(j+0) : Int)+1) = -5 := by push_cast; omega
  have a₁ : k + ((↑(j+1) : Int)+1) = -4 := by push_cast; omega
  rw [a₀,a₁, fixed (-5) 3 (by decide),fixed (-4) 3 (by decide)]

theorem bound_pos_inward (s : Int → PartialQuotient) (k : Int) (hk : 18 < k)
    (hd : ∀ z, (s z).val ≤ 3)
    (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d)
    (h : ArmWindows profile (fun z => (s z).val))
    (a : Label) (hp : 0 < a.per.length)
    (greedy : greedyReceipt (reversed profile) a = true)
    (never : neverMotif a [2,3,1,2,1] = true)
    (init : pref (outwardLeft s k) 18 = pref (digit a) 18) :
    value 0 (outwardLeft s k) ≤ val a := by
  let N := (k-1).toNat
  have eN : (N : Int) = k-1 := Int.toNat_of_nonneg (by omega)
  apply sharp_from_first_disagreement (reversed profile) a (outwardLeft s k)
    (reverse_ne _ profile_nonempty) hp greedy (fun _ => hd _) init N
  · apply mismatch_from_motif a _ [2,3,1,2,1] hp never (k-6).toNat N
    · have E : (((k-6).toNat : ℕ) : Int) = k-6 := Int.toNat_of_nonneg (by omega)
      simp only [List.length_cons,List.length_nil]
      omega
    · exact pos_inward_motif s k hk fixed
  · intro i hi h18 he
    rw [trial_eq_motif _ _ _ (by omega) he]
    exact pos_backward_legal s h k i (by omega) (by omega)

theorem bound_neg_inward (s : Int → PartialQuotient) (k : Int) (hk : k < -18)
    (hd : ∀ z, (s z).val ≤ 3)
    (fixed : ∀ z d, rootAt profile z = some d → (s z).val = d)
    (h : ArmWindows profile (fun z => (s z).val))
    (a : Label) (hp : 0 < a.per.length)
    (greedy : greedyReceipt (reversed profile) a = true)
    (never : neverMotif a [3,3] = true)
    (init : pref (outwardRight s k) 18 = pref (digit a) 18) :
    value 0 (outwardRight s k) ≤ val a := by
  let N := (-k-1).toNat
  have eN : (N : Int) = -k-1 := Int.toNat_of_nonneg (by omega)
  apply sharp_from_first_disagreement (reversed profile) a (outwardRight s k)
    (reverse_ne _ profile_nonempty) hp greedy (fun _ => hd _) init N
  · apply mismatch_from_motif a _ [3,3] hp never (-k-6).toNat N
    · have E : (((-k-6).toNat : ℕ) : Int) = -k-6 := Int.toNat_of_nonneg (by omega)
      simp only [List.length_cons,List.length_nil]
      omega
    · exact neg_inward_motif s k hk fixed
  · intro i hi h18 he
    rw [trial_eq_motif _ _ _ (by omega) he]
    exact neg_forward_legal s h k i (by omega) (by omega)

theorem bound_pos_outward (s : Int → PartialQuotient) (k : Int) (hk : 0 < k)
    (hd : ∀ z, (s z).val ≤ 3)
    (h : ArmWindows profile (fun z => (s z).val))
    (init : pref (outwardRight s k) 18 = pref (digit commonLabel) 18) :
    value 0 (outwardRight s k) ≤ val commonLabel := by
  apply sharp_from_always profile commonLabel (outwardRight s k)
    profile_nonempty (by decide +kernel) common_right_greedy (fun _ => hd _) init
  intro i h18 he
  rw [trial_eq_motif _ _ _ (by omega) he]
  exact pos_forward_legal s h k hk i (by omega)

theorem bound_neg_outward (s : Int → PartialQuotient) (k : Int) (hk : k < 0)
    (hd : ∀ z, (s z).val ≤ 3)
    (h : ArmWindows profile (fun z => (s z).val))
    (init : pref (outwardLeft s k) 18 = pref (digit commonLabel) 18) :
    value 0 (outwardLeft s k) ≤ val commonLabel := by
  apply sharp_from_always profile commonLabel (outwardLeft s k)
    profile_nonempty (by decide +kernel) common_right_greedy (fun _ => hd _) init
  intro i h18 he
  rw [trial_eq_motif _ _ _ (by omega) he]
  exact neg_backward_legal s h k hk i (by omega)

#print axioms bound_pos_inward
#print axioms bound_neg_inward
#print axioms bound_pos_outward
#print axioms bound_neg_outward
end Berstein.OutwardGuard
