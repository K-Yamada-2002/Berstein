import OutwardGrowingArms

namespace Berstein.GrowingSplice
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.PrefixPath Berstein.R7Point Berstein.Splice20 Berstein.OutwardGuard

def sepStart (k : ℕ) := mark k + radius k + 2

theorem sep_end (k : ℕ) : start (k+1) = sepStart k+sepLen k := by
  rw [start_succ]
  unfold sepStart mark blockLength
  omega

theorem right_read (u v : ℕ → PartialQuotient) (k n : ℕ)
    (hmark : mark k < n) (hend : n < start (k+1)) :
    spliceDigits u v n = padded v k (n-mark k-1) := by
  let i := n-mark k-1
  have hr := rightPart_len v k
  have hri : i < (rightPart v k).length := by
    have q := sep_end k
    unfold sepStart at q
    dsimp [i]
    omega
  have hi : i < (between u v k).length := by
    unfold between
    simp only [List.length_append]
    omega
  have e := between_get u v k i hi
  rw [show mark k+1+i = n by dsimp [i]; omega] at e
  rw [between,List.getElem?_append_left hri] at e
  have F : rightPart v k = padPrefix v k ++ List.replicate (sepLen k) two := by
    simp only [rightPart,padPrefix,pq_two,List.append_assoc]
  rw [← e, F]
  change ((padPrefix v k ++ List.replicate (sepLen k) two)[i]?).getD (pq 2) = _
  by_cases h : i < (padPrefix v k).length
  · rw [List.getElem?_append_left h]
    rfl
  · rw [List.getElem?_append_right (by omega),padded_two v k i (by
      simpa only [padPrefix_len] using Nat.le_of_not_gt h)]
    simp [List.getElem?_replicate,pq_two]
    split <;> rfl

theorem left_read (u v : ℕ → PartialQuotient) (k n : ℕ)
    (hstart : start k ≤ n) (hmark : n < mark k) :
    spliceDigits u v n = padded u k (mark k-n-1) := by
  let i := n-start k
  have hL := leftPart_len u k
  have M : mark k = start k + radius k+1 := rfl
  have hm : i < (leftPart u k).length := by dsimp [i]; omega
  have hi : i < blockLength k := by
    unfold blockLength
    omega
  have H := spliceDigits_at_offset u v k i hi
  rw [show start k+i = n by dsimp [i]; omega,paddedBlock_parts,
    List.append_assoc,List.getElem?_append_left hm] at H
  have e : leftPart u k = (padPrefix u k).reverse := by
    simp [leftPart,padPrefix,List.reverse_append]
  rw [e,List.getElem?_reverse (by rw [e,List.length_reverse] at hm; exact hm)] at H
  have idx : (padPrefix u k).length-1-i = mark k-n-1 := by
    rw [padPrefix_len]
    dsimp [i]
    omega
  rw [idx] at H
  exact H.trans (by rfl)

theorem sep_read (u v : ℕ → PartialQuotient) (k n : ℕ)
    (h₀ : sepStart k ≤ n) (h₁ : n < start (k+1)) :
    spliceDigits u v n = two := by
  have h := right_read u v k n (by unfold sepStart at h₀; omega) h₁
  rw [padded_two _ _ _ (by unfold sepStart at h₀; omega)] at h
  exact h

theorem right_reference (u v : ℕ → PartialQuotient) (k n : ℕ)
    (h₀ : mark k < n) (h₁ : n < start (k+1)) :
    spliceDigits u v n = rooted u (padded v k) ((n : ℤ)-mark k) := by
  rw [right_read u v k n h₀ h₁,rooted,if_neg (by omega),if_neg (by omega)]
  rw [show ((n : ℤ)-mark k-1).toNat = n-mark k-1 by omega]

theorem left_reference (u v : ℕ → PartialQuotient) (k n : ℕ)
    (h₀ : sepStart k ≤ n) (h₁ : n < mark (k+1)) :
    spliceDigits u v n = rooted (padded u (k+1)) v ((n : ℤ)-mark (k+1)) := by
  rw [rooted,if_neg (by omega),if_pos (by omega)]
  rw [show (-((n : ℤ)-mark (k+1))-1).toNat = mark (k+1)-n-1 by omega]
  by_cases H : n < start (k+1)
  · rw [sep_read u v k n h₀ H]
    exact (padded_two u (k+1) (mark (k+1)-n-1) (by
      have e : mark (k+1) = start (k+1)+radius (k+1)+1 := rfl
      omega)).symm
  · exact left_read u v (k+1) n (by omega) h₁

theorem matches_of_int_window (s : ℕ → PartialQuotient) (a : BiSequence)
    (n R : ℕ) (hn : R ≤ n) (c : ℤ)
    (h : ∀ j : ℤ, -(R : ℤ) ≤ j → j ≤ (R : ℤ) → s ((n : ℤ)+j).toNat = a (c+j)) :
    Matches s n R (a c) (outwardLeft a c) (outwardRight a c) := by
  refine ⟨?_,?_,?_⟩
  · simpa using h 0 (by omega) (by omega)
  · apply List.map_congr_left
    intro i hi
    have H := List.mem_range.mp hi
    have e := h (-((i : ℤ)+1)) (by omega) (by omega)
    rw [show ((n : ℤ)+ -((i : ℤ)+1)).toNat = n-1-i by omega,
      show c + -((i : ℤ)+1) = c - ((i : ℤ)+1) by omega] at e
    exact e
  · apply List.map_congr_left
    intro i hi
    have H := List.mem_range.mp hi
    have e := h ((i : ℤ)+1) (by omega) (by omega)
    simpa [forward,outwardRight,show ((n : ℤ)+(↑i+1)).toNat = n+1+i by omega,Nat.add_comm] using e

theorem between_radius (n R : ℕ) (hn : R+21 ≤ n)
    (hfar : ¬ ∃ k, n ≤ mark k+R ∧ mark k ≤ n+R) :
    ∃ k, mark k < n-R ∧ n+R < mark (k+1) := by
  let j := owner (n-R)
  have hj := owner_interval (n-R)
  change start j ≤ n-R ∧ n-R < start (j+1) at hj
  have out (k : ℕ) : mark k < n-R ∨ n+R < mark k := by
    by_contra! hu
    exact hfar ⟨k,by omega,by omega⟩
  rcases out j with hjm | hjm
  · refine ⟨j,hjm,(out (j+1)).resolve_left ?_⟩
    have := (mark_in_block (j+1)).1
    omega
  · have hpos : j ≠ 0 := by
      intro he
      rw [he] at hjm
      have h0 : mark 0 = 21 := by decide
      omega
    refine ⟨j-1,?_,?_⟩
    · have hh := (mark_in_block (j-1)).2
      rw [show j-1+1 = j by omega] at hh
      omega
    · rwa [show j-1+1 = j by omega]

#print axioms right_reference
#print axioms left_reference
#print axioms matches_of_int_window
#print axioms between_radius
end Berstein.GrowingSplice
