import OutwardGrowingMatch

namespace Berstein.FlexibleSplice
open HallRay.ContinuedFraction Berstein.OutwardGuard Berstein.GrowingSplice
open Berstein.Splice20 (Matches backward forward)
variable (choosePad : List Nat → Nat)
def paddedBlock (u v : Nat → PartialQuotient) (k : Nat) : Word :=
  let a := copied u k
  let b := copied v k
  [pq (choosePad (a.map Subtype.val))] ++ a.reverse ++ [pq 3] ++ b ++
    [pq (choosePad (b.map Subtype.val))] ++ List.replicate (sepLen k) (pq 2)

def spliceDigits (u v : Nat → PartialQuotient) (n : Nat) : PartialQuotient :=
  let k := owner n
  ((paddedBlock choosePad u v k)[n-start k]?).getD (pq 2)

theorem paddedBlock_length (u v : Nat → PartialQuotient) (k : Nat) :
    (paddedBlock choosePad u v k).length = blockLength k := by
  simp [paddedBlock,copied_length,blockLength,sepLen]
  omega

theorem spliceDigits_le (u v : Nat → PartialQuotient) (n : Nat)
    (good : ∀ w, (pq (choosePad w)).val ≤ 3)
    (hu : ∀ k, (u k).val ≤ 3) (hv : ∀ k, (v k).val ≤ 3) :
    (spliceDigits choosePad u v n).val ≤ 3 := by
  unfold spliceDigits
  dsimp only
  cases h : (paddedBlock choosePad u v (owner n))[n-start (owner n)]? with
  | none => decide
  | some d =>
    have hmem := List.mem_of_getElem? h
    change d.val ≤ 3
    simp [paddedBlock] at hmem
    rcases hmem with h | h | h | h | h | h
    · subst d; exact good _
    · obtain ⟨i,hi,rfl⟩ := List.mem_map.mp h; exact hu i
    · subst d; decide
    · obtain ⟨i,hi,rfl⟩ := List.mem_map.mp h; exact hv i
    · subst d; exact good _
    · rw [h.2]; decide

theorem spliceDigits_at_offset (u v : Nat → PartialQuotient) (k i : Nat) (hi : i < blockLength k) :
    spliceDigits choosePad u v (start k+i) = ((paddedBlock choosePad u v k)[i]?).getD (pq 2) := by
  have hk : owner (start k+i) = k := by
    apply owner_unique
    · omega
    · rw [start_succ]; omega
  unfold spliceDigits
  simp [hk]

theorem spliceDigits_at_mark (u v : Nat → PartialQuotient) (k : Nat) :
    spliceDigits choosePad u v (mark k) = pq 3 := by
  rw [show mark k = start k + (radius k + 1) by unfold mark; omega]
  have hi : radius k + 1 < blockLength k := by unfold blockLength; omega
  rw [spliceDigits_at_offset choosePad u v k _ hi]
  have hr : radius k + 1 = ([pq (choosePad ((copied u k).map Subtype.val))] ++ (copied u k).reverse).length := by
    simp [copied_length, Nat.add_comm]
  rw [hr]
  simp only [paddedBlock, List.append_assoc]
  -- Read immediately after the left pad and the left copied arm.
  rw [← List.append_assoc ([pq (choosePad ((copied u k).map Subtype.val))]) (copied u k).reverse]
  rw [List.getElem?_append_right (by omega)]
  simp

theorem spliceDigits_left (u v : Nat → PartialQuotient) (k j : Nat) (hj : j < radius k) :
    spliceDigits choosePad u v (mark k-1-j) = u j := by
  have hoff : mark k-1-j = start k+(radius k-j) := by unfold mark; omega
  have hi : radius k-j < blockLength k := by unfold blockLength; omega
  rw [hoff, spliceDigits_at_offset choosePad u v k _ hi]
  simp only [paddedBlock,List.append_assoc]
  rw [List.getElem?_append_right (by simp; omega)]
  rw [List.getElem?_append_left (by simp [copied_length]; omega)]
  have he : radius k - j - [pq (choosePad ((copied u k).map Subtype.val))].length + j + 1 =
      (copied u k).length := by simp [copied_length]; omega
  rw [List.getElem?_reverse' he]
  simp [copied,List.getElem?_range hj]

theorem spliceDigits_right (u v : Nat → PartialQuotient) (k j : Nat) (hj : j < radius k) :
    spliceDigits choosePad u v (mark k+1+j) = v j := by
  have hoff : mark k+1+j = start k+(radius k+2+j) := by unfold mark; omega
  have hi : radius k+2+j < blockLength k := by unfold blockLength; omega
  rw [hoff, spliceDigits_at_offset choosePad u v k _ hi]
  let a := copied u k
  let b := copied v k
  let p := [pq (choosePad (a.map Subtype.val))] ++ a.reverse ++ [pq 3]
  let q := [pq (choosePad (b.map Subtype.val))] ++ List.replicate (sepLen k) (pq 2)
  have hword : paddedBlock choosePad u v k = p ++ (b ++ q) := by
    simp [paddedBlock,p,q,a,b,List.append_assoc]
  rw [hword]
  have hp : p.length = radius k+2 := by simp [p,a,copied_length]
  rw [List.getElem?_append_right (by rw [hp]; omega)]
  rw [show radius k+2+j-p.length = j by rw [hp]; omega]
  rw [List.getElem?_append_left (by simpa [b,copied_length] using hj)]
  simp [b,copied,List.getElem?_range hj]

theorem splice_matches_mark (u v : Nat → PartialQuotient) (k N : Nat) (hN : N ≤ radius k) :
    Matches (spliceDigits choosePad u v) (mark k) N (pq 3) u v := by
  refine ⟨spliceDigits_at_mark choosePad u v k,?_,?_⟩
  · apply List.map_congr_left
    intro j hj
    exact spliceDigits_left choosePad u v k j ((List.mem_range.mp hj).trans_le hN)
  · apply List.map_congr_left
    intro j hj
    exact spliceDigits_right choosePad u v k j ((List.mem_range.mp hj).trans_le hN)

theorem splice_matches_near_mark (u v : Nat → PartialQuotient) (n N k : Nat)
    (hfar : start N + N ≤ n) (hnear₁ : n ≤ mark k + N) (hnear₂ : mark k ≤ n + N) :
    (n = mark k ∧ Matches (spliceDigits choosePad u v) n N (pq 3) u v) ∨
    (∃ j < N, Matches (spliceDigits choosePad u v) n N (u j) (fun l => u (j+1+l)) (toward u v j)) ∨
    (∃ j < N, Matches (spliceDigits choosePad u v) n N (v j) (toward v u j) (fun l => v (j+1+l))) := by
  obtain ⟨hNk,hleft,hright⟩ := marked_window_inside N n k hfar hnear₁ hnear₂
  have hmark : mark k = start k + radius k + 1 := rfl
  rcases lt_trichotomy n (mark k) with hlt | he | hgt
  · right; left
    let j := mark k-1-n
    have hj : j < radius k := by dsimp [j]; omega
    have hn : n = mark k-1-j := by dsimp [j]; omega
    refine ⟨j, by dsimp [j]; omega, ?_, ?_, ?_⟩
    · rw [hn]; exact spliceDigits_left choosePad u v k j hj
    · apply List.map_congr_left
      intro l hl
      have hl' := List.mem_range.mp hl
      have hidx : n-1-l = mark k-1-(j+1+l) := by omega
      unfold backward
      rw [hidx]
      exact spliceDigits_left choosePad u v k _ (by omega)
    · apply List.map_congr_left
      intro l hl
      have hl' := List.mem_range.mp hl
      unfold forward
      by_cases h₁ : l < j
      · rw [show n+1+l = mark k-1-(j-1-l) by omega]
        simpa only [toward,h₁,if_true] using spliceDigits_left choosePad u v k (j-1-l) (by omega)
      · by_cases h₂ : l = j
        · rw [show n+1+l = mark k by omega]
          simpa only [toward,h₁,h₂,lt_irrefl,if_false,if_true] using spliceDigits_at_mark choosePad u v k
        · rw [show n+1+l = mark k+1+(l-j-1) by omega]
          simpa only [toward,h₁,h₂,if_false] using spliceDigits_right choosePad u v k (l-j-1) (by omega)
  · left
    refine ⟨he, ?_⟩
    rw [he]
    exact splice_matches_mark choosePad u v k N (by unfold radius; omega)
  · right; right
    let j := n-1-mark k
    have hj : j < radius k := by dsimp [j]; omega
    have hn : n = mark k+1+j := by dsimp [j]; omega
    refine ⟨j, by dsimp [j]; omega, ?_, ?_, ?_⟩
    · rw [hn]; exact spliceDigits_right choosePad u v k j hj
    · apply List.map_congr_left
      intro l hl
      have hl' := List.mem_range.mp hl
      unfold backward
      by_cases h₁ : l < j
      · rw [show n-1-l = mark k+1+(j-1-l) by omega]
        simpa only [toward,h₁,if_true] using spliceDigits_right choosePad u v k (j-1-l) (by omega)
      · by_cases h₂ : l = j
        · rw [show n-1-l = mark k by omega]
          simpa only [toward,h₁,h₂,lt_irrefl,if_false,if_true] using spliceDigits_at_mark choosePad u v k
        · rw [show n-1-l = mark k-1-(l-j-1) by omega]
          simpa only [toward,h₁,h₂,if_false] using spliceDigits_left choosePad u v k (l-j-1) (by omega)
    · apply List.map_congr_left
      intro l hl
      have hl' := List.mem_range.mp hl
      unfold forward
      rw [show n+1+l = mark k+1+(j+1+l) by omega]
      exact spliceDigits_right choosePad u v k _ (by omega)


#print axioms splice_matches_mark
#print axioms splice_matches_near_mark






def leftPart (u : Nat → PartialQuotient) (k : Nat) : Word :=
  [pq (choosePad ((copied u k).map Subtype.val))] ++ (copied u k).reverse

def rightPart (v : Nat → PartialQuotient) (k : Nat) : Word :=
  copied v k ++ [pq (choosePad ((copied v k).map Subtype.val))] ++ List.replicate (sepLen k) (pq 2)

def between (u v : Nat → PartialQuotient) (k : Nat) : Word := rightPart choosePad v k ++ leftPart choosePad u (k+1)

theorem leftPart_len (u : Nat → PartialQuotient) (k : Nat) :
    (leftPart choosePad u k).length = radius k + 1 := by simp [leftPart,copied_length,Nat.add_comm]

theorem rightPart_len (v : Nat → PartialQuotient) (k : Nat) :
    (rightPart choosePad v k).length = radius k + 1 + sepLen k := by simp [rightPart,copied_length]; omega

theorem between_len (u v : Nat → PartialQuotient) (k : Nat) :
    (between choosePad u v k).length = mark (k+1) - (mark k + 1) := by
  simp only [between,List.length_append,leftPart_len,rightPart_len]
  rw [show mark (k+1) = start k + blockLength k + radius (k+1) + 1
    by rw [mark,start_succ]]
  unfold mark blockLength
  omega

theorem paddedBlock_parts (u v : Nat → PartialQuotient) (k : Nat) :
    paddedBlock choosePad u v k = (leftPart choosePad u k ++ [pq 3]) ++ rightPart choosePad v k := by
  simp [paddedBlock,leftPart,rightPart,List.append_assoc]

theorem between_get (u v : Nat → PartialQuotient) (k i : Nat)
    (hi : i < (between choosePad u v k).length) :
    ((between choosePad u v k)[i]?).getD (pq 2) = spliceDigits choosePad u v (mark k+1+i) := by
  have hr := rightPart_len choosePad v k
  have hl := leftPart_len choosePad u (k+1)
  have hL : (leftPart choosePad u k ++ [pq 3]).length = radius k + 2 := by
    simp [leftPart_len]
  unfold between
  by_cases he : i < (rightPart choosePad v k).length
  · have hidx : mark k+1+i = start k + (radius k+2+i) := by unfold mark; omega
    have hoff : radius k + 2 + i < blockLength k := by unfold blockLength; omega
    rw [List.getElem?_append_left he, hidx, spliceDigits_at_offset choosePad u v k _ hoff,
      paddedBlock_parts, List.getElem?_append_right (l₁ := leftPart choosePad u k ++ [pq 3]) (by omega)]
    rw [show radius k + 2 + i - (leftPart choosePad u k ++ [pq 3]).length = i by omega]
  · have hin : i - (rightPart choosePad v k).length < (leftPart choosePad u (k+1)).length := by
      simp only [between,List.length_append] at hi
      omega
    have hoff : i - (rightPart choosePad v k).length < blockLength (k+1) := by
      unfold blockLength; omega
    have hidx : mark k+1+i = start (k+1) + (i-(rightPart choosePad v k).length) := by
      rw [start_succ]; unfold mark blockLength; omega
    rw [List.getElem?_append_right (l₁ := rightPart choosePad v k) (by omega), hidx,
      spliceDigits_at_offset choosePad u v (k+1) _ hoff, paddedBlock_parts, List.append_assoc,
      List.getElem?_append_left (l₁ := leftPart choosePad u (k+1)) hin]


end Berstein.FlexibleSplice
