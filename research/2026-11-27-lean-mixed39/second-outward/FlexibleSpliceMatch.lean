import FlexibleSpliceGeom

namespace Berstein.FlexibleSplice
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.PrefixPath Berstein.R7Point Berstein.OutwardGuard Berstein.GrowingSplice
open Berstein.Splice20 (Matches backward forward)
variable (choosePad : List Nat → Nat)
def padPrefix (u : ℕ → PartialQuotient) (k : ℕ) : Word :=
  copied u k ++ [pq (choosePad ((copied u k).map Subtype.val))]

def padded (u : ℕ → PartialQuotient) (k : ℕ) : ℕ → PartialQuotient := digits (padPrefix choosePad u k)

@[simp] theorem padPrefix_len (u : ℕ → PartialQuotient) (k : ℕ) :
    (padPrefix choosePad u k).length = radius k + 1 := by simp [padPrefix,copied_length]

theorem padded_agrees (u : ℕ → PartialQuotient) (k i : ℕ) (hi : i < radius k) :
    padded choosePad u k i = u i := by
  have E : i < (copied u k).length := by simpa [copied_length] using hi
  unfold padded digits padPrefix
  rw [List.getElem?_append_left E]
  simp [copied,List.getElem?_range hi]

theorem padded_two (u : ℕ → PartialQuotient) (k i : ℕ) (hi : radius k+1 ≤ i) :
    padded choosePad u k i = two := by
  have E : (padPrefix choosePad u k).length ≤ i := by simpa using hi
  simp [padded,digits,List.getElem?_eq_none E]

theorem padded_le (u : ℕ → PartialQuotient) (k : ℕ)
    (good : ∀ w, (pq (choosePad w)).val ≤ 3) (hu : ∀ j, (u j).val ≤ 3) :
    ∀ j, (padded choosePad u k j).val ≤ 3 := by
  apply digits_ternary
  intro x hx
  simp only [padPrefix,List.mem_append,List.mem_singleton] at hx
  rcases hx with hx | rfl
  · obtain ⟨i,_,rfl⟩ := List.mem_map.mp hx
    exact hu i
  · exact good _

theorem right_read (u v : ℕ → PartialQuotient) (k n : ℕ)
    (hmark : mark k < n) (hend : n < start (k+1)) :
    spliceDigits choosePad u v n = padded choosePad v k (n-mark k-1) := by
  let i := n-mark k-1
  have hr := rightPart_len choosePad v k
  have hri : i < (rightPart choosePad v k).length := by
    have q := sep_end k
    unfold sepStart at q
    dsimp [i]
    omega
  have hi : i < (between choosePad u v k).length := by
    unfold between
    simp only [List.length_append]
    omega
  have e := between_get choosePad u v k i hi
  rw [show mark k+1+i = n by dsimp [i]; omega] at e
  rw [between,List.getElem?_append_left hri] at e
  have F : rightPart choosePad v k = padPrefix choosePad v k ++ List.replicate (sepLen k) two := by
    simp only [rightPart,padPrefix,pq_two,List.append_assoc]
  rw [← e, F]
  change ((padPrefix choosePad v k ++ List.replicate (sepLen k) two)[i]?).getD (pq 2) = _
  by_cases h : i < (padPrefix choosePad v k).length
  · rw [List.getElem?_append_left h]
    rfl
  · rw [List.getElem?_append_right (by omega),padded_two choosePad v k i (by
      simpa only [padPrefix_len] using Nat.le_of_not_gt h)]
    simp [List.getElem?_replicate,pq_two]
    split <;> rfl

theorem left_read (u v : ℕ → PartialQuotient) (k n : ℕ)
    (hstart : start k ≤ n) (hmark : n < mark k) :
    spliceDigits choosePad u v n = padded choosePad u k (mark k-n-1) := by
  let i := n-start k
  have hL := leftPart_len choosePad u k
  have M : mark k = start k + radius k+1 := rfl
  have hm : i < (leftPart choosePad u k).length := by dsimp [i]; omega
  have hi : i < blockLength k := by
    unfold blockLength
    omega
  have H := spliceDigits_at_offset choosePad u v k i hi
  rw [show start k+i = n by dsimp [i]; omega,paddedBlock_parts,
    List.append_assoc,List.getElem?_append_left hm] at H
  have e : leftPart choosePad u k = (padPrefix choosePad u k).reverse := by
    simp [leftPart,padPrefix,List.reverse_append]
  rw [e,List.getElem?_reverse (by rw [e,List.length_reverse] at hm; exact hm)] at H
  have idx : (padPrefix choosePad u k).length-1-i = mark k-n-1 := by
    rw [padPrefix_len]
    dsimp [i]
    omega
  rw [idx] at H
  exact H.trans (by rfl)

theorem sep_read (u v : ℕ → PartialQuotient) (k n : ℕ)
    (h₀ : sepStart k ≤ n) (h₁ : n < start (k+1)) :
    spliceDigits choosePad u v n = two := by
  have h := right_read choosePad u v k n (by unfold sepStart at h₀; omega) h₁
  rw [padded_two choosePad _ _ _ (by unfold sepStart at h₀; omega)] at h
  exact h

theorem right_reference (u v : ℕ → PartialQuotient) (k n : ℕ)
    (h₀ : mark k < n) (h₁ : n < start (k+1)) :
    spliceDigits choosePad u v n = rooted u (padded choosePad v k) ((n : ℤ)-mark k) := by
  rw [right_read choosePad u v k n h₀ h₁,rooted,if_neg (by omega),if_neg (by omega)]
  rw [show ((n : ℤ)-mark k-1).toNat = n-mark k-1 by omega]

theorem left_reference (u v : ℕ → PartialQuotient) (k n : ℕ)
    (h₀ : sepStart k ≤ n) (h₁ : n < mark (k+1)) :
    spliceDigits choosePad u v n = rooted (padded choosePad u (k+1)) v ((n : ℤ)-mark (k+1)) := by
  rw [rooted,if_neg (by omega),if_pos (by omega)]
  rw [show (-((n : ℤ)-mark (k+1))-1).toNat = mark (k+1)-n-1 by omega]
  by_cases H : n < start (k+1)
  · rw [sep_read choosePad u v k n h₀ H]
    exact (padded_two choosePad u (k+1) (mark (k+1)-n-1) (by
      have e : mark (k+1) = start (k+1)+radius (k+1)+1 := rfl
      omega)).symm
  · exact left_read choosePad u v (k+1) n (by omega) h₁


end Berstein.FlexibleSplice
