import Mixed39SpliceSeam
import Mixed39SpliceDigits

namespace Berstein.Mixed39.Splice
open HallRay.ContinuedFraction
open Guard
open Berstein.Mixed39.Cell4 (pq)

def leftPart (u : Nat → PartialQuotient) (k : Nat) : Word :=
  [pq (pad ((copied u k).map Subtype.val))] ++ (copied u k).reverse

def rightPart (v : Nat → PartialQuotient) (k : Nat) : Word :=
  copied v k ++ [pq (pad ((copied v k).map Subtype.val))] ++ List.replicate 5 (pq 2)

def between (u v : Nat → PartialQuotient) (k : Nat) : Word := rightPart v k ++ leftPart u (k+1)

theorem leftPart_len (u : Nat → PartialQuotient) (k : Nat) :
    (leftPart u k).length = radius k + 1 := by simp [leftPart,copied_length,Nat.add_comm]

theorem rightPart_len (v : Nat → PartialQuotient) (k : Nat) :
    (rightPart v k).length = radius k + 6 := by simp [rightPart,copied_length]

theorem between_len (u v : Nat → PartialQuotient) (k : Nat) :
    (between u v k).length = mark (k+1) - (mark k + 1) := by
  simp only [between,List.length_append,leftPart_len,rightPart_len]
  rw [show mark (k+1) = start k + blockLength k + radius (k+1) + 1
    by rw [mark,start_succ]]
  unfold mark blockLength
  omega

theorem paddedBlock_parts (u v : Nat → PartialQuotient) (k : Nat) :
    paddedBlock u v k = (leftPart u k ++ [pq 3]) ++ rightPart v k := by
  simp [paddedBlock,leftPart,rightPart,List.append_assoc]

theorem between_get (u v : Nat → PartialQuotient) (k i : Nat)
    (hi : i < (between u v k).length) :
    ((between u v k)[i]?).getD (pq 2) = spliceDigits u v (mark k+1+i) := by
  have hr := rightPart_len v k
  have hl := leftPart_len u (k+1)
  have hL : (leftPart u k ++ [pq 3]).length = radius k + 2 := by
    simp [leftPart_len]
  unfold between
  by_cases he : i < (rightPart v k).length
  · have hidx : mark k+1+i = start k + (radius k+2+i) := by unfold mark; omega
    have hoff : radius k + 2 + i < blockLength k := by unfold blockLength; omega
    rw [List.getElem?_append_left he, hidx, spliceDigits_at_offset u v k _ hoff,
      paddedBlock_parts, List.getElem?_append_right (l₁ := leftPart u k ++ [pq 3]) (by omega)]
    rw [show radius k + 2 + i - (leftPart u k ++ [pq 3]).length = i by omega]
  · have hin : i - (rightPart v k).length < (leftPart u (k+1)).length := by
      simp only [between,List.length_append] at hi
      omega
    have hoff : i - (rightPart v k).length < blockLength (k+1) := by
      unfold blockLength; omega
    have hidx : mark k+1+i = start (k+1) + (i-(rightPart v k).length) := by
      rw [start_succ]; unfold mark blockLength; omega
    rw [List.getElem?_append_right (l₁ := rightPart v k) (by omega), hidx,
      spliceDigits_at_offset u v (k+1) _ hoff, paddedBlock_parts, List.append_assoc,
      List.getElem?_append_left (l₁ := leftPart u (k+1)) hin]

theorem pq_pad_value (u : List Nat) : (pq (pad u)).val = pad u := by
  unfold pad; split <;> decide

theorem between_map (u v : Nat → PartialQuotient) (k : Nat) :
    (between u v k).map Subtype.val = seam (natPrefix v (radius k)) (natPrefix u (radius (k+1))) := by
  simp [between,rightPart,leftPart,copied,natPrefix,seam,separator,List.map_map,
    List.map_reverse,Function.comp_def,pq_pad_value,List.append_assoc]
  rfl

theorem ternary_prefix (u : Nat → PartialQuotient) (h : ∀ k, (u k).val ≤ 3)
    (k : Nat) : ∀ x ∈ natPrefix u k, x ∈ [1,2,3] := by
  intro a ha
  obtain ⟨i,_,rfl⟩ := List.mem_map.mp ha
  exact digit_mem _ (h i)

theorem between_legal (u v : Nat → PartialQuotient)
    (hu : ∀ k, (u k).val ≤ 3) (hv : ∀ k, (v k).val ≤ 3)
    (hlu : ∀ i, hasBan (natPrefix u i) = false) (hlv : ∀ i, hasBan (natPrefix v i) = false)
    (k : Nat) : hasBan ((between u v k).map Subtype.val) = false := by
  rw [between_map]
  exact arbitrary_seam_legal (ternary_prefix _ hv _) (ternary_prefix _ hu _) (hlv _) (hlu _)

def chronological (s : Nat → PartialQuotient) (start length : Nat) : List Nat :=
  (List.range length).map (fun i => (s (start+i)).val)

theorem chronological_window (s : Nat → PartialQuotient) (n : Nat) (hn : 6 ≤ n) :
    (natPrefix (backward s n) 6).reverse ++ (s n).val :: natPrefix (forward s n) 6 =
    chronological s (n-6) 13 := by
  apply List.ext_getElem
  · simp [natPrefix,chronological]
  · intro i hi hright
    have h6 : (natPrefix (backward s n) 6).length = 6 := by simp [natPrefix]
    have hrev : ((natPrefix (backward s n) 6).reverse).length = 6 := by simp [h6]
    have hi13 : i < 13 := by simpa [chronological] using hright
    by_cases hm : i < 6
    · rw [List.getElem_append_left (by omega)]
      have hi' : i < (natPrefix (backward s n) 6).length := by omega
      simp only [List.getElem_reverse, natPrefix, List.length_map, List.length_range,
        List.getElem_map, List.getElem_range, chronological, backward]
      congr 2
      omega
    · rw [List.getElem_append_right (by omega)]
      by_cases hzero : i = 6
      · subst i
        simp [hrev,chronological,show n-6+6 = n by omega]
      · have hip : i-6 = (i-7)+1 := by omega
        simp only [hrev, chronological, List.getElem_map, List.getElem_range]
        have hin : i - 6 < ((s n).val :: natPrefix (forward s n) 6).length := by
          simp [natPrefix]; omega
        apply Option.some.inj
        rw [← List.getElem?_eq_getElem hin, hip]
        have hik : i-7 < 6 := by omega
        simp only [List.getElem?_cons_succ, natPrefix, List.getElem?_map,
          List.getElem?_range hik, Option.map_some, forward]
        rw [show n + 1 + (i - 7) = n - 6 + i by omega]

theorem find_between (n : Nat) (hn : 8 ≤ n)
    (h : ¬ ∃ k, n ≤ mark k + 6 ∧ mark k ≤ n+6) :
    ∃ k, mark k < n-6 ∧ n+6 < mark (k+1) := by
  let j := owner (n-6)
  have hj := owner_interval (n-6)
  change start j ≤ n-6 ∧ n-6 < start (j+1) at hj
  have out (j : Nat) : mark j < n-6 ∨ n+6 < mark j := by
    by_contra! hu
    exact h ⟨j,by omega, by omega⟩
  rcases out j with hjm | hjm
  · refine ⟨j,hjm,(out (j+1)).resolve_left ?_⟩
    have := (mark_in_block (j+1)).1
    omega
  · have hpos : j ≠ 0 := by
      intro he
      rw [he] at hjm
      have h0 : mark 0 = 13 := by decide
      omega
    refine ⟨j-1,?_,?_⟩
    · have hh := (mark_in_block (j-1)).2
      rw [show j-1+1 = j by omega] at hh
      omega
    · rwa [show j-1+1 = j by omega]

theorem chronological_infix (u v : Nat → PartialQuotient) (n k : Nat)
    (hl : mark k < n-6) (hr : n+6 < mark (k+1)) :
    chronological (spliceDigits u v) (n-6) 13 <:+: (between u v k).map Subtype.val := by
  let w := (between u v k).map Subtype.val
  let i := n-6-(mark k+1)
  have hi : i+13 ≤ w.length := by
    simp only [w,List.length_map,between_len]
    dsimp [i]
    omega
  have eq : chronological (spliceDigits u v) (n-6) 13 = (w.drop i).take 13 := by
    apply List.ext_getElem
    · simp only [chronological,List.length_map,List.length_range,List.length_take,List.length_drop]
      omega
    · intro q hq hqr
      have hix : i+q < (between u v k).length := by
        simp only [chronological,List.length_map,List.length_range] at hq
        simp only [w,List.length_map] at hi
        omega
      have he := between_get u v k (i+q) hix
      rw [List.getElem?_eq_getElem hix] at he
      have hv : mark k + 1 + (i + q) = n - 6 + q := by dsimp [i]; omega
      simp only [chronological, List.getElem_map,List.getElem_range,List.getElem_take,
        List.getElem_drop,w]
      rw [← hv, ← he]
      rfl
  rw [eq]
  exact (List.take_prefix 13 (w.drop i)).isInfix.trans (List.drop_suffix i w).isInfix

theorem legal_away (u v : Nat → PartialQuotient)
    (hu : ∀ k, (u k).val ≤ 3) (hv : ∀ k, (v k).val ≤ 3)
    (hlu : ∀ i, hasBan (natPrefix u i) = false)
    (hlv : ∀ i, hasBan (natPrefix v i) = false)
    (n : Nat) (hn : 8 ≤ n) (hm : ¬ ∃ k, n ≤ mark k + 6 ∧ mark k ≤ n+6) :
    hasBan ((natPrefix (backward (spliceDigits u v) n) 6).reverse ++
        (spliceDigits u v n).val :: natPrefix (forward (spliceDigits u v) n) 6) = false := by
  rw [chronological_window _ _ (by omega)]
  obtain ⟨k,hl,hr⟩ := find_between n hn hm
  apply hasBan_false_of_no_infix
  intro b hb hi
  exact ban_infix_of_false (between_legal u v hu hv hlu hlv k) hb
    (hi.trans (chronological_infix u v n k hl hr))

/-- The padded one-sided word realizes the height of any eligible pair
of legal arms. No separate unmarked-window legality hypothesis remains. -/
theorem splice_realizes_height (u v : Nat → PartialQuotient)
    (hu : ∀ k, (u k).val ≤ 3) (hv : ∀ k, (v k).val ≤ 3)
    (hlu : ∀ i, hasBan (natPrefix u i) = false)
    (hlv : ∀ i, hasBan (natPrefix v i) = false)
    (i j : Nat) (hroot : RootFamily (natPrefix u i) (natPrefix v j)) (ht : (cutoff : ℝ) ≤ markedHeight u v) :
    Filter.limsup (oneSidedHeight (spliceDigits u v)) Filter.atTop = markedHeight u v := by
  apply splice_limsup_of_legalAway u v hu hv ht
  · exact offcenter_bound u v i j hroot hu hv hlu hlv
  · exact legal_away u v hu hv hlu hlv

#print axioms legal_away
#print axioms splice_realizes_height
end Berstein.Mixed39.Splice
