import AdaptiveBudExactAnchors

namespace Berstein.AdaptiveBudPacket
open Berstein.AdaptiveWidthGeometry
open HallRay.ContinuedFraction

theorem restriction_hull {i j : Nat} (hi : i < 15)
    (h : sides[i]!.restrictTo = (j:Int)) :
    j < 15 ∧ exactLo i ≤ exactLo j ∧ exactHi j ≤ exactHi i := by
  rcases state_cases hi with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
  all_goals norm_num [sides] at h
  all_goals
    first
    | omega
    | have hj : j=10 := by omega
      subst j
      norm_num [exactLo,exactHi] <;> linarith [sqrt10_bounds.1,sqrt10_bounds.2,sqrt1495_bounds.1,sqrt1495_bounds.2]
    | have hj : j=11 := by omega
      subst j
      norm_num [exactLo,exactHi] <;> linarith [sqrt10_bounds.1,sqrt10_bounds.2,sqrt1495_bounds.1,sqrt1495_bounds.2]
    | have hj : j=12 := by omega
      subst j
      norm_num [exactLo,exactHi] <;> linarith [sqrt10_bounds.1,sqrt10_bounds.2,sqrt1495_bounds.1,sqrt1495_bounds.2]
    | have hj : j=13 := by omega
      subst j
      norm_num [exactLo,exactHi] <;> linarith [sqrt10_bounds.1,sqrt10_bounds.2,sqrt1495_bounds.1,sqrt1495_bounds.2]
    | have hj : j=14 := by omega
      subst j
      norm_num [exactLo,exactHi] <;> linarith [sqrt10_bounds.1,sqrt10_bounds.2,sqrt1495_bounds.1,sqrt1495_bounds.2]

theorem walk_valid_state {i j : Nat} {w : List Nat} (hi : i < 15)
    (hw : walk i w = some j) : j < 15 := by
  induction w generalizing i j with
  | nil =>
    have e : i=j := Option.some.inj hw
    simpa [← e] using hi
  | cons d w ih =>
    unfold walk at hw
    split at hw
    · rename_i h
      have he : edge i d = some sides[i]!.next[d-1]!.toNat := by
        unfold edge
        simp only [Bool.and_eq_true, decide_eq_true_eq] at h ⊢
        split
        · rfl
        · rename_i hn
          try simp only [Bool.and_eq_true, decide_eq_true_eq] at hn
          aesop
      exact ih (edge_state he).2.2.1 hw
    · contradiction

theorem word_hull {i j : Nat} {w : List Nat} (hi : i < 15)
    (hw : walk i w = some j) {x : ℝ} (hx : exactLo j ≤ x ∧ x ≤ exactHi j) :
    j < 15 ∧ exactLo i ≤ wordImage w x ∧ wordImage w x ≤ exactHi i := by
  induction w generalizing i j x with
  | nil =>
    have e : i=j := Option.some.inj hw
    subst j
    exact ⟨hi,hx⟩
  | cons d w ih =>
    unfold walk at hw
    split at hw
    · rename_i h
      have he : edge i d = some sides[i]!.next[d-1]!.toNat := by
        unfold edge
        simp only [Bool.and_eq_true, decide_eq_true_eq] at h ⊢
        split
        · rfl
        · rename_i hn
          try simp only [Bool.and_eq_true, decide_eq_true_eq] at hn
          aesop
      obtain ⟨_,hd,hj,hv⟩ := edge_state he
      obtain ⟨hj',hh⟩ := ih hj hw hx
      have hd0 : 0 < d := by simp at hd; omega
      have H := @edge_maps_hull i sides[i]!.next[d-1]!.toNat ⟨d,hd0⟩ hi hj he _ hh
      exact ⟨hj',H⟩
    · contradiction

theorem legal_word_hull {i j : Nat} {w : List Nat} (hi : i < 15)
    (hw : legal i w j = true) {x : ℝ} (hx : exactLo j ≤ x ∧ x ≤ exactHi j) :
    exactLo i ≤ wordImage w x ∧ wordImage w x ≤ exactHi i := by
  unfold legal at hw
  split at hw
  · contradiction
  · rename_i k hk
    simp only [Bool.or_eq_true,decide_eq_true_eq] at hw
    rcases hw with rfl|h
    · exact (word_hull hi hk hx).2
    · have hk' := walk_valid_state hi hk
      obtain ⟨_,h1,h2⟩ := restriction_hull hk' h
      exact (word_hull hi hk ⟨h1.trans hx.1,hx.2.trans h2⟩).2

#print axioms restriction_hull
#print axioms word_hull
#print axioms legal_word_hull
end Berstein.AdaptiveBudPacket
