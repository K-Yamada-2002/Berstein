import Mixed39SpliceAnalytic
import Mixed39SplicePad

namespace Berstein.Mixed39.Splice
open HallRay.ContinuedFraction
open Guard
open Berstein.Mixed39.Cell4 (pq)

def copied (u : Nat → PartialQuotient) (k : Nat) : Word :=
  (List.range (radius k)).map u

def paddedBlock (u v : Nat → PartialQuotient) (k : Nat) : Word :=
  let a := copied u k
  let b := copied v k
  [pq (pad (a.map Subtype.val))] ++ a.reverse ++ [pq 3] ++ b ++
    [pq (pad (b.map Subtype.val))] ++ List.replicate 5 (pq 2)

def spliceDigits (u v : Nat → PartialQuotient) (n : Nat) : PartialQuotient :=
  let k := owner n
  ((paddedBlock u v k)[n-start k]?).getD (pq 2)

theorem copied_length (u : Nat → PartialQuotient) (k : Nat) :
    (copied u k).length = radius k := by simp [copied]

theorem paddedBlock_length (u v : Nat → PartialQuotient) (k : Nat) :
    (paddedBlock u v k).length = blockLength k := by
  simp [paddedBlock,copied_length,blockLength]
  omega

theorem pad_le (a : List Nat) : (pq (pad a)).val ≤ 3 := by
  unfold pad
  split <;> decide

theorem spliceDigits_le (u v : Nat → PartialQuotient) (n : Nat)
    (hu : ∀ k, (u k).val ≤ 3) (hv : ∀ k, (v k).val ≤ 3) :
    (spliceDigits u v n).val ≤ 3 := by
  unfold spliceDigits
  dsimp only
  cases h : (paddedBlock u v (owner n))[n-start (owner n)]? with
  | none => decide
  | some d =>
    have hmem := List.mem_of_getElem? h
    change d.val ≤ 3
    simp [paddedBlock] at hmem
    rcases hmem with h | h | h | h | h | h
    · subst d; exact pad_le _
    · obtain ⟨i,hi,rfl⟩ := List.mem_map.mp h; exact hu i
    · subst d; decide
    · obtain ⟨i,hi,rfl⟩ := List.mem_map.mp h; exact hv i
    · subst d; exact pad_le _
    · subst d; decide

theorem spliceDigits_at_offset (u v : Nat → PartialQuotient) (k i : Nat) (hi : i < blockLength k) :
    spliceDigits u v (start k+i) = ((paddedBlock u v k)[i]?).getD (pq 2) := by
  have hk : owner (start k+i) = k := by
    apply owner_unique
    · omega
    · rw [start_succ]; omega
  unfold spliceDigits
  simp [hk]

theorem spliceDigits_at_mark (u v : Nat → PartialQuotient) (k : Nat) :
    spliceDigits u v (mark k) = pq 3 := by
  rw [show mark k = start k + (radius k + 1) by unfold mark; omega]
  have hi : radius k + 1 < blockLength k := by unfold blockLength; omega
  rw [spliceDigits_at_offset u v k _ hi]
  have hr : radius k + 1 = ([pq (pad ((copied u k).map Subtype.val))] ++ (copied u k).reverse).length := by
    simp [copied_length, Nat.add_comm]
  rw [hr]
  simp only [paddedBlock, List.append_assoc]
  -- Read immediately after the left pad and the left copied arm.
  rw [← List.append_assoc ([pq (pad ((copied u k).map Subtype.val))]) (copied u k).reverse]
  rw [List.getElem?_append_right (by omega)]
  simp

theorem spliceDigits_left (u v : Nat → PartialQuotient) (k j : Nat) (hj : j < radius k) :
    spliceDigits u v (mark k-1-j) = u j := by
  have hoff : mark k-1-j = start k+(radius k-j) := by unfold mark; omega
  have hi : radius k-j < blockLength k := by unfold blockLength; omega
  rw [hoff, spliceDigits_at_offset u v k _ hi]
  simp only [paddedBlock,List.append_assoc]
  rw [List.getElem?_append_right (by simp; omega)]
  rw [List.getElem?_append_left (by simp [copied_length]; omega)]
  have he : radius k - j - [pq (pad ((copied u k).map Subtype.val))].length + j + 1 =
      (copied u k).length := by simp [copied_length]; omega
  rw [List.getElem?_reverse' he]
  simp [copied,List.getElem?_range hj]

theorem spliceDigits_right (u v : Nat → PartialQuotient) (k j : Nat) (hj : j < radius k) :
    spliceDigits u v (mark k+1+j) = v j := by
  have hoff : mark k+1+j = start k+(radius k+2+j) := by unfold mark; omega
  have hi : radius k+2+j < blockLength k := by unfold blockLength; omega
  rw [hoff, spliceDigits_at_offset u v k _ hi]
  let a := copied u k
  let b := copied v k
  let p := [pq (pad (a.map Subtype.val))] ++ a.reverse ++ [pq 3]
  let q := [pq (pad (b.map Subtype.val))] ++ List.replicate 5 (pq 2)
  have hword : paddedBlock u v k = p ++ (b ++ q) := by
    simp [paddedBlock,p,q,a,b,List.append_assoc]
  rw [hword]
  have hp : p.length = radius k+2 := by simp [p,a,copied_length]
  rw [List.getElem?_append_right (by rw [hp]; omega)]
  rw [show radius k+2+j-p.length = j by rw [hp]; omega]
  rw [List.getElem?_append_left (by simpa [b,copied_length] using hj)]
  simp [b,copied,List.getElem?_range hj]

theorem splice_matches_mark (u v : Nat → PartialQuotient) (k N : Nat) (hN : N ≤ radius k) :
    Matches (spliceDigits u v) (mark k) N (pq 3) u v := by
  refine ⟨spliceDigits_at_mark u v k,?_,?_⟩
  · apply List.map_congr_left
    intro j hj
    exact spliceDigits_left u v k j ((List.mem_range.mp hj).trans_le hN)
  · apply List.map_congr_left
    intro j hj
    exact spliceDigits_right u v k j ((List.mem_range.mp hj).trans_le hN)

theorem splice_matches_near_mark (u v : Nat → PartialQuotient) (n N k : Nat)
    (hfar : start N + N ≤ n) (hnear₁ : n ≤ mark k + N) (hnear₂ : mark k ≤ n + N) :
    Matches (spliceDigits u v) n N (pq 3) u v ∨
    (∃ j, Matches (spliceDigits u v) n N (u j) (fun l => u (j+1+l)) (toward u v j)) ∨
    (∃ j, Matches (spliceDigits u v) n N (v j) (toward v u j) (fun l => v (j+1+l))) := by
  obtain ⟨hNk,hleft,hright⟩ := marked_window_inside N n k hfar hnear₁ hnear₂
  have hmark : mark k = start k + radius k + 1 := rfl
  rcases lt_trichotomy n (mark k) with hlt | he | hgt
  · right; left
    let j := mark k-1-n
    have hj : j < radius k := by dsimp [j]; omega
    have hn : n = mark k-1-j := by dsimp [j]; omega
    refine ⟨j, ?_, ?_, ?_⟩
    · rw [hn]; exact spliceDigits_left u v k j hj
    · apply List.map_congr_left
      intro l hl
      have hl' := List.mem_range.mp hl
      have hidx : n-1-l = mark k-1-(j+1+l) := by omega
      unfold backward
      rw [hidx]
      exact spliceDigits_left u v k _ (by omega)
    · apply List.map_congr_left
      intro l hl
      have hl' := List.mem_range.mp hl
      unfold forward
      by_cases h₁ : l < j
      · rw [show n+1+l = mark k-1-(j-1-l) by omega]
        simpa only [toward,h₁,if_true] using spliceDigits_left u v k (j-1-l) (by omega)
      · by_cases h₂ : l = j
        · rw [show n+1+l = mark k by omega]
          simpa only [toward,h₁,h₂,lt_irrefl,if_false,if_true] using spliceDigits_at_mark u v k
        · rw [show n+1+l = mark k+1+(l-j-1) by omega]
          simpa only [toward,h₁,h₂,if_false] using spliceDigits_right u v k (l-j-1) (by omega)
  · left
    rw [he]
    exact splice_matches_mark u v k N (by unfold radius; omega)
  · right; right
    let j := n-1-mark k
    have hj : j < radius k := by dsimp [j]; omega
    have hn : n = mark k+1+j := by dsimp [j]; omega
    refine ⟨j, ?_, ?_, ?_⟩
    · rw [hn]; exact spliceDigits_right u v k j hj
    · apply List.map_congr_left
      intro l hl
      have hl' := List.mem_range.mp hl
      unfold backward
      by_cases h₁ : l < j
      · rw [show n-1-l = mark k+1+(j-1-l) by omega]
        simpa only [toward,h₁,if_true] using spliceDigits_right u v k (j-1-l) (by omega)
      · by_cases h₂ : l = j
        · rw [show n-1-l = mark k by omega]
          simpa only [toward,h₁,h₂,lt_irrefl,if_false,if_true] using spliceDigits_at_mark u v k
        · rw [show n-1-l = mark k-1-(l-j-1) by omega]
          simpa only [toward,h₁,h₂,if_false] using spliceDigits_left u v k (l-j-1) (by omega)
    · apply List.map_congr_left
      intro l hl
      have hl' := List.mem_range.mp hl
      unfold forward
      rw [show n+1+l = mark k+1+(j+1+l) by omega]
      exact spliceDigits_right u v k _ (by omega)

noncomputable def markedHeight (u v : Nat → PartialQuotient) : ℝ :=
  3 + value 0 u + value 0 v

/-- What remains for the one-sided splice is the purely symbolic legality
of windows with no mark. All marked windows and the limsup transition are proved. -/
theorem splice_limsup_of_legalAway (u v : Nat → PartialQuotient)
    (hu : ∀ i, (u i).val ≤ 3) (hv : ∀ i, (v i).val ≤ 3)
    (ht : (cutoff : ℝ) ≤ markedHeight u v)
    (hguard : ∀ j, sideHeight u v j ≤ (cutoff : ℝ) ∧ sideHeight v u j ≤ (cutoff : ℝ))
    (legalAway : ∀ n ≥ 8, (¬ ∃ k, n ≤ mark k + 6 ∧ mark k ≤ n+6) →
      hasBan ((natPrefix (backward (spliceDigits u v) n) 6).reverse ++
        (spliceDigits u v n).val :: natPrefix (forward (spliceDigits u v) n) 6) = false) :
    Filter.limsup (oneSidedHeight (spliceDigits u v)) Filter.atTop = markedHeight u v := by
  apply splice_limsup_of_windows _ u v (pq 3) (markedHeight u v)
      (fun n => spliceDigits_le u v n hu hv) ?_ ht ?_
      (fun N k hN => splice_matches_mark u v k N hN)
  · rfl
  · intro N hN n hn
    by_cases he : ∃ k, n ≤ mark k + N ∧ mark k ≤ n+N
    · obtain ⟨k,h₁,h₂⟩ := he
      rcases splice_matches_near_mark u v n N k hn h₁ h₂ with h | ⟨j,h⟩ | ⟨j,h⟩
      · right
        exact ⟨pq 3,u,v,h,le_rfl⟩
      · right
        exact ⟨u j,_,_,h,(hguard j).1.trans ht⟩
      · right
        refine ⟨v j,_,_,h,?_⟩
        have hd := (hguard j).2.trans ht
        dsimp [sideHeight] at hd
        linarith
    · left
      have hn8 : 8 ≤ n := by have := self_le_start N; omega
      apply legalAway n hn8
      rintro ⟨k,h₁,h₂⟩
      exact he ⟨k,by omega,by omega⟩

end Berstein.Mixed39.Splice
#print axioms Berstein.Mixed39.Splice.spliceDigits_at_mark

#print axioms Berstein.Mixed39.Splice.splice_matches_mark

#print axioms Berstein.Mixed39.Splice.splice_matches_near_mark

#print axioms Berstein.Mixed39.Splice.splice_limsup_of_legalAway
