import GuardSplice20
import GuardPad20

/-!
Shared symbolic realization for R7 and W13 using one digit per pad and
13 twos between pads. The rooted two-sided word gives a one-sided Perron
witness. The copied-word and owner index structure is adapted from the
Mixed39Splice modules. This does not verify that the full successor table
realizes every value in either interval, and it uses the one-sided CF
formulation rather than an independent Lean formalization of Perron's theorem.
The two total guard receipts are run by Lean evaluation; the respective
membership theorems are conditional on their acceptance.
-/

namespace Berstein.Splice20
open HallRay.ContinuedFraction Berstein.Pad20
theorem strict_start : StrictMono start := by
  apply strictMono_nat_of_lt_succ
  intro k
  rw [start_succ]
  unfold blockLength
  omega

theorem self_le_start (k : Nat) : k ≤ start k := by
  unfold start
  omega

theorem mark_in_block (k : Nat) : start k ≤ mark k ∧ mark k < start (k+1) := by
  rw [start_succ]
  unfold mark blockLength
  omega

theorem exists_owner (n : Nat) : ∃ k, n < start (k+1) :=
  ⟨n, lt_of_lt_of_le (by omega) (self_le_start (n+1))⟩

def owner (n : Nat) : Nat := Nat.find (exists_owner n)

theorem owner_interval (n : Nat) :
    start (owner n) ≤ n ∧ n < start (owner n + 1) := by
  refine ⟨?_,Nat.find_spec (exists_owner n)⟩
  cases he : owner n with
  | zero => simp [start]
  | succ k =>
      have hd : k < Nat.find (exists_owner n) := by change k < owner n; omega
      exact le_of_not_gt (Nat.find_min (exists_owner n) hd)

theorem owner_unique (n k : Nat) (hl : start k ≤ n) (hr : n < start (k+1)) :
    owner n = k := by
  have ho := owner_interval n
  by_contra hne
  rcases lt_or_gt_of_ne hne with hlt | hgt
  · have hh : start (owner n+1) ≤ start k := strict_start.monotone (by omega)
    omega
  · have hh : start (k+1) ≤ start (owner n) := strict_start.monotone (by omega)
    omega

theorem owner_mark (k : Nat) : owner (mark k) = k :=
  owner_unique _ _ (mark_in_block k).1 (mark_in_block k).2

/-- A marked window far enough into the concatenation lies wholly in the
copied part of its block. Its left endpoints are written without Nat subtraction. -/
theorem marked_window_inside (N n k : Nat)
    (hfar : start N + N ≤ n) (hnear₁ : n ≤ mark k + N) (hnear₂ : mark k ≤ n + N) :
    N ≤ k ∧ start k + 1 + N ≤ n ∧ n + N ≤ mark k + radius k := by
  have hNk : N ≤ k := by
    by_contra hb
    have hs : start (k+1) ≤ start N := strict_start.monotone (by omega)
    have hm := (mark_in_block k).2
    omega
  exact ⟨hNk, by unfold mark radius at *; omega, by unfold radius at *; omega⟩



def pq (n : Nat) : PartialQuotient := ⟨max 1 n, by omega⟩
def toward (u v : Nat → PartialQuotient) (n k : Nat) : PartialQuotient :=
  if k < n then u (n - 1 - k) else if k = n then pq 3 else v (k - n - 1)

variable {long : Bool}

def copied (u : Nat → PartialQuotient) (k : Nat) : Word :=
  (List.range (radius k)).map u

def paddedBlock (u v : Nat → PartialQuotient) (k : Nat) : Word :=
  let a := copied u k
  let b := copied v k
  [pq (pad long (a.map Subtype.val))] ++ a.reverse ++ [pq 3] ++ b ++
    [pq (pad long (b.map Subtype.val))] ++ List.replicate 13 (pq 2)

def spliceDigits (u v : Nat → PartialQuotient) (n : Nat) : PartialQuotient :=
  let k := owner n
  ((paddedBlock (long := long) u v k)[n-start k]?).getD (pq 2)

theorem copied_length (u : Nat → PartialQuotient) (k : Nat) :
    (copied u k).length = radius k := by simp [copied]

theorem paddedBlock_length (u v : Nat → PartialQuotient) (k : Nat) :
    (paddedBlock (long := long) u v k).length = blockLength k := by
  simp [paddedBlock,copied_length,blockLength]
  omega

theorem pad_le (a : List Nat) : (pq (pad long a)).val ≤ 3 := by
  unfold pad
  split <;> decide

theorem spliceDigits_le (u v : Nat → PartialQuotient) (n : Nat)
    (hu : ∀ k, (u k).val ≤ 3) (hv : ∀ k, (v k).val ≤ 3) :
    (spliceDigits (long := long) u v n).val ≤ 3 := by
  unfold spliceDigits
  dsimp only
  cases h : (paddedBlock (long := long) u v (owner n))[n-start (owner n)]? with
  | none => decide
  | some d =>
    have hmem := List.mem_of_getElem? h
    change d.val ≤ 3
    simp [paddedBlock] at hmem
    rcases hmem with h | h | h | h | h | h
    · subst d; exact pad_le (long := long) _
    · obtain ⟨i,hi,rfl⟩ := List.mem_map.mp h; exact hu i
    · subst d; decide
    · obtain ⟨i,hi,rfl⟩ := List.mem_map.mp h; exact hv i
    · subst d; exact pad_le (long := long) _
    · subst d; decide

theorem spliceDigits_at_offset (u v : Nat → PartialQuotient) (k i : Nat) (hi : i < blockLength k) :
    spliceDigits (long := long) u v (start k+i) = ((paddedBlock (long := long) u v k)[i]?).getD (pq 2) := by
  have hk : owner (start k+i) = k := by
    apply owner_unique
    · omega
    · rw [start_succ]; omega
  unfold spliceDigits
  simp [hk]

theorem spliceDigits_at_mark (u v : Nat → PartialQuotient) (k : Nat) :
    spliceDigits (long := long) u v (mark k) = pq 3 := by
  rw [show mark k = start k + (radius k + 1) by unfold mark; omega]
  have hi : radius k + 1 < blockLength k := by unfold blockLength; omega
  rw [spliceDigits_at_offset (long := long) u v k _ hi]
  have hr : radius k + 1 = ([pq (pad long ((copied u k).map Subtype.val))] ++ (copied u k).reverse).length := by
    simp [copied_length, Nat.add_comm]
  rw [hr]
  simp only [paddedBlock, List.append_assoc]
  -- Read immediately after the left pad and the left copied arm.
  rw [← List.append_assoc ([pq (pad long ((copied u k).map Subtype.val))]) (copied u k).reverse]
  rw [List.getElem?_append_right (by omega)]
  simp

theorem spliceDigits_left (u v : Nat → PartialQuotient) (k j : Nat) (hj : j < radius k) :
    spliceDigits (long := long) u v (mark k-1-j) = u j := by
  have hoff : mark k-1-j = start k+(radius k-j) := by unfold mark; omega
  have hi : radius k-j < blockLength k := by unfold blockLength; omega
  rw [hoff, spliceDigits_at_offset (long := long) u v k _ hi]
  simp only [paddedBlock,List.append_assoc]
  rw [List.getElem?_append_right (by simp; omega)]
  rw [List.getElem?_append_left (by simp [copied_length]; omega)]
  have he : radius k - j - [pq (pad long ((copied u k).map Subtype.val))].length + j + 1 =
      (copied u k).length := by simp [copied_length]; omega
  rw [List.getElem?_reverse' he]
  simp [copied,List.getElem?_range hj]

theorem spliceDigits_right (u v : Nat → PartialQuotient) (k j : Nat) (hj : j < radius k) :
    spliceDigits (long := long) u v (mark k+1+j) = v j := by
  have hoff : mark k+1+j = start k+(radius k+2+j) := by unfold mark; omega
  have hi : radius k+2+j < blockLength k := by unfold blockLength; omega
  rw [hoff, spliceDigits_at_offset (long := long) u v k _ hi]
  let a := copied u k
  let b := copied v k
  let p := [pq (pad long (a.map Subtype.val))] ++ a.reverse ++ [pq 3]
  let q := [pq (pad long (b.map Subtype.val))] ++ List.replicate 13 (pq 2)
  have hword : paddedBlock (long := long) u v k = p ++ (b ++ q) := by
    simp [paddedBlock,p,q,a,b,List.append_assoc]
  rw [hword]
  have hp : p.length = radius k+2 := by simp [p,a,copied_length]
  rw [List.getElem?_append_right (by rw [hp]; omega)]
  rw [show radius k+2+j-p.length = j by rw [hp]; omega]
  rw [List.getElem?_append_left (by simpa [b,copied_length] using hj)]
  simp [b,copied,List.getElem?_range hj]

theorem splice_matches_mark (u v : Nat → PartialQuotient) (k N : Nat) (hN : N ≤ radius k) :
    Matches (spliceDigits (long := long) u v) (mark k) N (pq 3) u v := by
  refine ⟨spliceDigits_at_mark (long := long) u v k,?_,?_⟩
  · apply List.map_congr_left
    intro j hj
    exact spliceDigits_left (long := long) u v k j ((List.mem_range.mp hj).trans_le hN)
  · apply List.map_congr_left
    intro j hj
    exact spliceDigits_right (long := long) u v k j ((List.mem_range.mp hj).trans_le hN)

theorem splice_matches_near_mark (u v : Nat → PartialQuotient) (n N k : Nat)
    (hfar : start N + N ≤ n) (hnear₁ : n ≤ mark k + N) (hnear₂ : mark k ≤ n + N) :
    (n = mark k ∧ Matches (spliceDigits (long := long) u v) n N (pq 3) u v) ∨
    (∃ j < N, Matches (spliceDigits (long := long) u v) n N (u j) (fun l => u (j+1+l)) (toward u v j)) ∨
    (∃ j < N, Matches (spliceDigits (long := long) u v) n N (v j) (toward v u j) (fun l => v (j+1+l))) := by
  obtain ⟨hNk,hleft,hright⟩ := marked_window_inside N n k hfar hnear₁ hnear₂
  have hmark : mark k = start k + radius k + 1 := rfl
  rcases lt_trichotomy n (mark k) with hlt | he | hgt
  · right; left
    let j := mark k-1-n
    have hj : j < radius k := by dsimp [j]; omega
    have hn : n = mark k-1-j := by dsimp [j]; omega
    refine ⟨j, by dsimp [j]; omega, ?_, ?_, ?_⟩
    · rw [hn]; exact spliceDigits_left (long := long) u v k j hj
    · apply List.map_congr_left
      intro l hl
      have hl' := List.mem_range.mp hl
      have hidx : n-1-l = mark k-1-(j+1+l) := by omega
      unfold backward
      rw [hidx]
      exact spliceDigits_left (long := long) u v k _ (by omega)
    · apply List.map_congr_left
      intro l hl
      have hl' := List.mem_range.mp hl
      unfold forward
      by_cases h₁ : l < j
      · rw [show n+1+l = mark k-1-(j-1-l) by omega]
        simpa only [toward,h₁,if_true] using spliceDigits_left (long := long) u v k (j-1-l) (by omega)
      · by_cases h₂ : l = j
        · rw [show n+1+l = mark k by omega]
          simpa only [toward,h₁,h₂,lt_irrefl,if_false,if_true] using spliceDigits_at_mark (long := long) u v k
        · rw [show n+1+l = mark k+1+(l-j-1) by omega]
          simpa only [toward,h₁,h₂,if_false] using spliceDigits_right (long := long) u v k (l-j-1) (by omega)
  · left
    refine ⟨he, ?_⟩
    rw [he]
    exact splice_matches_mark (long := long) u v k N (by unfold radius; omega)
  · right; right
    let j := n-1-mark k
    have hj : j < radius k := by dsimp [j]; omega
    have hn : n = mark k+1+j := by dsimp [j]; omega
    refine ⟨j, by dsimp [j]; omega, ?_, ?_, ?_⟩
    · rw [hn]; exact spliceDigits_right (long := long) u v k j hj
    · apply List.map_congr_left
      intro l hl
      have hl' := List.mem_range.mp hl
      unfold backward
      by_cases h₁ : l < j
      · rw [show n-1-l = mark k+1+(j-1-l) by omega]
        simpa only [toward,h₁,if_true] using spliceDigits_right (long := long) u v k (j-1-l) (by omega)
      · by_cases h₂ : l = j
        · rw [show n-1-l = mark k by omega]
          simpa only [toward,h₁,h₂,lt_irrefl,if_false,if_true] using spliceDigits_at_mark (long := long) u v k
        · rw [show n-1-l = mark k-1-(l-j-1) by omega]
          simpa only [toward,h₁,h₂,if_false] using spliceDigits_left (long := long) u v k (l-j-1) (by omega)
    · apply List.map_congr_left
      intro l hl
      have hl' := List.mem_range.mp hl
      unfold forward
      rw [show n+1+l = mark k+1+(j+1+l) by omega]
      exact spliceDigits_right (long := long) u v k _ (by omega)


#print axioms splice_matches_mark
#print axioms splice_matches_near_mark
end Berstein.Splice20


namespace Berstein.Splice20
open HallRay.ContinuedFraction Berstein.Pad20 Berstein.GuardCases

variable {long : Bool}
def leftPart (u : Nat → PartialQuotient) (k : Nat) : Word :=
  [pq (pad long ((copied u k).map Subtype.val))] ++ (copied u k).reverse

def rightPart (v : Nat → PartialQuotient) (k : Nat) : Word :=
  copied v k ++ [pq (pad long ((copied v k).map Subtype.val))] ++ List.replicate 13 (pq 2)

def between (u v : Nat → PartialQuotient) (k : Nat) : Word := rightPart (long := long) v k ++ leftPart (long := long) u (k+1)

theorem leftPart_len (u : Nat → PartialQuotient) (k : Nat) :
    (leftPart (long := long) u k).length = radius k + 1 := by simp [leftPart,copied_length,Nat.add_comm]

theorem rightPart_len (v : Nat → PartialQuotient) (k : Nat) :
    (rightPart (long := long) v k).length = radius k + 14 := by simp [rightPart,copied_length]

theorem between_len (u v : Nat → PartialQuotient) (k : Nat) :
    (between (long := long) u v k).length = mark (k+1) - (mark k + 1) := by
  simp only [between,List.length_append,leftPart_len,rightPart_len]
  rw [show mark (k+1) = start k + blockLength k + radius (k+1) + 1
    by rw [mark,start_succ]]
  unfold mark blockLength
  omega

theorem paddedBlock_parts (u v : Nat → PartialQuotient) (k : Nat) :
    paddedBlock (long := long) u v k = (leftPart (long := long) u k ++ [pq 3]) ++ rightPart (long := long) v k := by
  simp [paddedBlock,leftPart,rightPart,List.append_assoc]

theorem between_get (u v : Nat → PartialQuotient) (k i : Nat)
    (hi : i < (between (long := long) u v k).length) :
    ((between (long := long) u v k)[i]?).getD (pq 2) = spliceDigits (long := long) u v (mark k+1+i) := by
  have hr := rightPart_len (long := long) v k
  have hl := leftPart_len (long := long) u (k+1)
  have hL : (leftPart (long := long) u k ++ [pq 3]).length = radius k + 2 := by
    simp [leftPart_len]
  unfold between
  by_cases he : i < (rightPart (long := long) v k).length
  · have hidx : mark k+1+i = start k + (radius k+2+i) := by unfold mark; omega
    have hoff : radius k + 2 + i < blockLength k := by unfold blockLength; omega
    rw [List.getElem?_append_left he, hidx, spliceDigits_at_offset (long := long) u v k _ hoff,
      paddedBlock_parts, List.getElem?_append_right (l₁ := leftPart (long := long) u k ++ [pq 3]) (by omega)]
    rw [show radius k + 2 + i - (leftPart (long := long) u k ++ [pq 3]).length = i by omega]
  · have hin : i - (rightPart (long := long) v k).length < (leftPart (long := long) u (k+1)).length := by
      simp only [between,List.length_append] at hi
      omega
    have hoff : i - (rightPart (long := long) v k).length < blockLength (k+1) := by
      unfold blockLength; omega
    have hidx : mark k+1+i = start (k+1) + (i-(rightPart (long := long) v k).length) := by
      rw [start_succ]; unfold mark blockLength; omega
    rw [List.getElem?_append_right (l₁ := rightPart (long := long) v k) (by omega), hidx,
      spliceDigits_at_offset (long := long) u v (k+1) _ hoff, paddedBlock_parts, List.append_assoc,
      List.getElem?_append_left (l₁ := leftPart (long := long) u (k+1)) hin]

theorem pq_pad_value (u : List Nat) : (pq (pad long u)).val = pad long u := by
  unfold pad; split <;> decide



def natPrefix (u : Nat → PartialQuotient) (n : Nat) : List Nat :=
  (List.range n).map (fun i ↦ (u i).val)

theorem between_map (u v : Nat → PartialQuotient) (k : Nat) :
    (between (long := long) u v k).map Subtype.val =
      seam long (natPrefix v (radius k)) (natPrefix u (radius (k+1))) := by
  simp [between,rightPart,leftPart,copied,natPrefix,seam,sep,List.map_map,
    List.map_reverse,Function.comp_def,pq_pad_value,List.append_assoc]
  rfl

def chronological (s : Nat → PartialQuotient) (start length : Nat) : List Nat :=
  (List.range length).map (fun i => (s (start+i)).val)

theorem chronological_window (s : Nat → PartialQuotient) (n : Nat) (hn : 20 ≤ n) :
    (natPrefix (backward s n) 20).reverse ++ (s n).val :: natPrefix (forward s n) 20 =
    chronological s (n-20) 41 := by
  apply List.ext_getElem
  · simp [natPrefix,chronological]
  · intro i hi hright
    have h6 : (natPrefix (backward s n) 20).length = 20 := by simp [natPrefix]
    have hrev : ((natPrefix (backward s n) 20).reverse).length = 20 := by simp [h6]
    have hi13 : i < 41 := by simpa [chronological] using hright
    by_cases hm : i < 20
    · rw [List.getElem_append_left (by omega)]
      have hi' : i < (natPrefix (backward s n) 20).length := by omega
      simp only [List.getElem_reverse, natPrefix, List.length_map, List.length_range,
        List.getElem_map, List.getElem_range, chronological, backward]
      congr 2
      omega
    · rw [List.getElem_append_right (by omega)]
      by_cases hzero : i = 20
      · subst i
        simp [hrev,chronological,show n-20+20 = n by omega]
      · have hip : i-20 = (i-21)+1 := by omega
        simp only [hrev, chronological, List.getElem_map, List.getElem_range]
        have hin : i - 20 < ((s n).val :: natPrefix (forward s n) 20).length := by
          simp [natPrefix]; omega
        apply Option.some.inj
        rw [← List.getElem?_eq_getElem hin, hip]
        have hik : i-21 < 20 := by omega
        simp only [List.getElem?_cons_succ, natPrefix, List.getElem?_map,
          List.getElem?_range hik, Option.map_some, forward]
        rw [show n + 1 + (i - 21) = n - 20 + i by omega]

theorem find_between (n : Nat) (hn : 41 ≤ n)
    (h : ¬ ∃ k, n ≤ mark k + 20 ∧ mark k ≤ n+20) :
    ∃ k, mark k < n-20 ∧ n+20 < mark (k+1) := by
  let j := owner (n-20)
  have hj := owner_interval (n-20)
  change start j ≤ n-20 ∧ n-20 < start (j+1) at hj
  have out (j : Nat) : mark j < n-20 ∨ n+20 < mark j := by
    by_contra! hu
    exact h ⟨j,by omega, by omega⟩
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

theorem chronological_infix (u v : Nat → PartialQuotient) (n k : Nat)
    (hl : mark k < n-20) (hr : n+20 < mark (k+1)) :
    chronological (spliceDigits (long := long) u v) (n-20) 41 <:+: (between (long := long) u v k).map Subtype.val := by
  let w := (between (long := long) u v k).map Subtype.val
  let i := n-20-(mark k+1)
  have hi : i+41 ≤ w.length := by
    simp only [w,List.length_map,between_len]
    dsimp [i]
    omega
  have eq : chronological (spliceDigits (long := long) u v) (n-20) 41 = (w.drop i).take 41 := by
    apply List.ext_getElem
    · simp only [chronological,List.length_map,List.length_range,List.length_take,List.length_drop]
      omega
    · intro q hq hqr
      have hix : i+q < (between (long := long) u v k).length := by
        simp only [chronological,List.length_map,List.length_range] at hq
        simp only [w,List.length_map] at hi
        omega
      have he := between_get (long := long) u v k (i+q) hix
      rw [List.getElem?_eq_getElem hix] at he
      have hv : mark k + 1 + (i + q) = n - 20 + q := by dsimp [i]; omega
      simp only [chronological, List.getElem_map,List.getElem_range,List.getElem_take,
        List.getElem_drop,w]
      rw [← hv, ← he]
      rfl
  rw [eq]
  exact (List.take_prefix 41 (w.drop i)).isInfix.trans (List.drop_suffix i w).isInfix



theorem legal_away (p : Profile) (u v : Nat → PartialQuotient) (n : Nat)
    (hn : 41 ≤ n) (hm : ¬ ∃ k, n ≤ mark k + 20 ∧ mark k ≤ n+20)
    (ne : ∀ b ∈ p.bans, b ≠ [])
    (hseam : ∀ k, Avoids p (seam long (natPrefix v (radius k)) (natPrefix u (radius (k+1))))) :
    Avoids p ((natPrefix (backward (spliceDigits (long := long) u v) n) 20).reverse ++
        (spliceDigits (long := long) u v n).val :: natPrefix (forward (spliceDigits (long := long) u v) n) 20) := by
  rw [chronological_window _ _ (by omega)]
  obtain ⟨k,hl,hr⟩ := find_between n hn hm
  have hf := chronological_infix (long := long) u v n k hl hr
  have hb := hseam k
  rw [← between_map] at hb
  apply (avoids_iff_infix p _ ne).2
  intro b hban hi
  exact (avoids_iff_infix p _ ne).1 hb b hban (hi.trans hf)

#print axioms legal_away

end Berstein.Splice20


namespace Berstein.Splice20
open HallRay.ContinuedFraction Berstein.Pad20 Berstein.GuardCases Berstein.GuardTree

theorem wordOf_prefix_infix (u v : Nat → PartialQuotient) (i j n : Nat)
    (hi : i ≤ n) (hj : j ≤ n) :
    wordOf (pref u i) (pref v j) <:+: wordOf (pref u n) (pref v n) := by
  have hp (w : Nat → PartialQuotient) (m : Nat) (hm : m ≤ n) :
      pref w m <+: pref w n := by
    refine ⟨(List.range (n-m)).map (fun i ↦ w (m+i)), ?_⟩
    unfold pref
    conv_rhs => rw [show n = m+(n-m) by omega, List.range_add]
    simp only [List.map_append, List.map_map, Function.comp_def]
  obtain ⟨a,ha⟩ := hp u i hi
  obtain ⟨b,hb⟩ := hp v j hj
  refine ⟨a.reverse.map Subtype.val,b.map Subtype.val,?_⟩
  unfold wordOf
  rw [← ha,← hb]
  simp [List.reverse_append,List.map_append,List.append_assoc]

theorem stream_toward_left (s : Int → PartialQuotient) (h0 : s 0 = pq 3) (j : Nat) :
    toward (outwardLeft s 0) (outwardRight s 0) j = outwardRight s (-((j : Int)+1)) := by
  funext k
  unfold toward outwardLeft outwardRight
  split
  · rename_i h
    congr 1
    omega
  · split
    · rename_i h
      rw [← h0]
      congr 1
      omega
    · rename_i h₁ h₂
      congr 1
      omega

theorem stream_toward_right (s : Int → PartialQuotient) (h0 : s 0 = pq 3) (j : Nat) :
    toward (outwardRight s 0) (outwardLeft s 0) j = outwardLeft s ((j : Int)+1) := by
  funext k
  unfold toward outwardLeft outwardRight
  split
  · rename_i h
    congr 1
    omega
  · split
    · rename_i h
      rw [← h0]
      congr 1
      omega
    · rename_i h₁ h₂
      congr 1
      omega

theorem stream_left_far (s : Int → PartialQuotient) (j : Nat) :
    (fun l ↦ outwardLeft s 0 (j+1+l)) = outwardLeft s (-((j : Int)+1)) := by
  funext l
  unfold outwardLeft
  congr 1
  omega

theorem stream_right_far (s : Int → PartialQuotient) (j : Nat) :
    (fun l ↦ outwardRight s 0 (j+1+l)) = outwardRight s ((j : Int)+1) := by
  funext l
  unfold outwardRight
  congr 1
  omega

theorem matching_pref (a b : Nat → PartialQuotient) (n i : Nat) (hi : i ≤ n)
    (h : pref a n = pref b n) : pref a i = pref b i := by
  have ht (w : Nat → PartialQuotient) : (pref w n).take i = pref w i := by
    simp [pref, ← List.map_take, List.take_range, Nat.min_eq_left hi]
  exact (ht a).symm.trans ((congrArg (List.take i) h).trans (ht b))

theorem near_impossible_of_stream (p : Profile) (s : Int → PartialQuotient) (k : Int)
    (i j : Nat) (center : (s k).val = 3)
    (fixed : ∀ z d, rootAt p z = some d → (s z).val = d)
    (bans : ArmAvoidance p (fun z ↦ (s z).val)) :
    impossible p (some k) (pref (outwardLeft s k) i) (pref (outwardRight s k) j) = false := by
  apply near_of_stream_window _ (fun z ↦ (s z).val) _ _ _ _ fixed bans
  have hlen : (wordOf (pref (outwardLeft s k) i) (pref (outwardRight s k) j)).length = i+1+j := by
    simp [wordOf]; omega
  rw [hlen,prefix_length]
  exact wordOf_stream s k i j center

theorem splice_realizes_from_rooted (p : Profile) (s : Int → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3)
    (fixed : ∀ z d, rootAt p z = some d → (s z).val = d)
    (bans : ArmAvoidance p (fun z ↦ (s z).val))
    (long : Bool) (ne : ∀ b ∈ p.bans, b ≠ [])
    (seams : ∀ k, Avoids p (seam long (natPrefix (outwardRight s 0) (radius k))
      (natPrefix (outwardLeft s 0) (radius (k+1)))))
    (hcap : (18/5 : ℚ) ≤ p.cap)
    (receipts : ∀ k : Int, k ≠ 0 → ∃ enc, replay p (regionalCase k) enc = true)
    (t : ℝ) (hcenter : (3 : ℝ) + value 0 (outwardLeft s 0) + value 0 (outwardRight s 0) = t)
    (ht : (p.cap : ℝ) ≤ t) :
    Filter.limsup (oneSidedHeight (spliceDigits (long := long) (outwardLeft s 0) (outwardRight s 0)))
      Filter.atTop = t := by
  let u := outwardLeft s 0
  let v := outwardRight s 0
  let mixed := spliceDigits (long := long) u v
  have h0 : s 0 = pq 3 := Subtype.ext (fixed 0 3 (by simp [rootAt]))
  apply limsup_of_guard_receipts p mixed u v (pq 3)
    (fun n ↦ spliceDigits_le (long := long) u v n (fun _ ↦ hs _) (fun _ ↦ hs _))
    hcap t ht (by exact hcenter)
    (fun N k hN ↦ splice_matches_mark (long := long) u v k N hN)
  refine ⟨start 20 + 20, ?_⟩
  intro n hn hnot h3
  change (spliceDigits (long := long) u v n).val = 3 at h3
  have hn41 : 41 ≤ n := by
    have h : 41 ≤ start 20 + 20 := by decide
    omega
  by_cases hm : ∃ k, n ≤ mark k + 20 ∧ mark k ≤ n + 20
  · obtain ⟨k,hn1,hn2⟩ := hm
    rcases splice_matches_near_mark (long := long) u v n 20 k hn hn1 hn2 with
      hm | ⟨j,hj,hm⟩ | ⟨j,hj,hm⟩
    · exfalso
      -- The match to the mark need not uniquely identify a word. The
      -- central alternative is ruled out by the positional construction.
      exact hnot k hm.1
    · let z : Int := -((j : Int)+1)
      obtain ⟨enc,rec⟩ := receipts z (by dsimp [z]; omega)
      have rz : regionalCase z = some z := by unfold regionalCase; rw [if_pos]; dsimp [z]; omega
      rw [rz] at rec
      refine ⟨some z,enc,rec,?_⟩
      intro a ha b hb
      obtain ⟨hc,hl,hr⟩ := hm
      rw [matching_pref _ _ 20 a ha hl,matching_pref _ _ 20 b hb hr]
      dsimp only [u,v]
      rw [stream_left_far,stream_toward_left _ h0]
      apply near_impossible_of_stream p s z a b _ fixed bans
      rw [hc] at h3
      exact h3
    · let z : Int := (j : Int)+1
      obtain ⟨enc,rec⟩ := receipts z (by dsimp [z]; omega)
      have rz : regionalCase z = some z := by unfold regionalCase; rw [if_pos]; dsimp [z]; omega
      rw [rz] at rec
      refine ⟨some z,enc,rec,?_⟩
      intro a ha b hb
      obtain ⟨hc,hl,hr⟩ := hm
      rw [matching_pref _ _ 20 a ha hl,matching_pref _ _ 20 b hb hr]
      dsimp only [u,v]
      rw [stream_toward_right _ h0,stream_right_far]
      apply near_impossible_of_stream p s z a b _ fixed bans
      rw [hc] at h3
      simpa [v,z,outwardRight] using h3
  · obtain ⟨enc,rec⟩ := receipts 21 (by decide)
    have hr : regionalCase 21 = none := by decide
    rw [hr] at rec
    refine ⟨none,enc,rec,?_⟩
    intro a ha b hb
    apply impossible_bulk_false
    have legal := legal_away (long := long) p u v n hn41 hm ne seams
    have hf := wordOf_prefix_infix (backward mixed n) (forward mixed n) a b 20 ha hb
    have hw : Avoids p (wordOf (pref (backward mixed n) 20) (pref (forward mixed n) 20)) := by
      simpa [wordOf,natPrefix,pref,mixed,h3,List.map_map,Function.comp_def] using legal
    exact (avoids_iff_infix p _ ne).2
      (fun x hx hi ↦ (avoids_iff_infix p _ ne).1 hw x hx (hi.trans hf))

#print axioms splice_realizes_from_rooted

theorem natPrefix_right_window (s : Int → PartialQuotient) (n : Nat) :
    natPrefix (outwardRight s 0) n = window (fun z ↦ (s z).val) 1 n := by
  apply List.ext_getElem
  · simp [natPrefix]
  · intro i h₁ h₂
    simp only [natPrefix,window,List.getElem_map,List.getElem_range,List.getElem_ofFn,outwardRight]
    congr 2
    omega

theorem natPrefix_left_window (s : Int → PartialQuotient) (n : Nat) :
    (natPrefix (outwardLeft s 0) n).reverse = window (fun z ↦ (s z).val) (-(n : Int)) n := by
  apply List.ext_getElem
  · simp [natPrefix]
  · intro i h₁ h₂
    have hi : i < n := by simpa only [window_length] using h₂
    simp only [natPrefix,window,List.getElem_reverse,List.getElem_map,List.getElem_range,
      List.getElem_ofFn,List.length_map,List.length_range,outwardLeft]
    congr 2
    omega

def ternaryPerronSpectrum : Set ℝ :=
  {t | ∃ s : Nat → PartialQuotient, (∀ n, (s n).val ≤ 3) ∧
    Filter.limsup (oneSidedHeight s) Filter.atTop = t}

/-- Reduces the one-sided Perron membership to realization by a rooted,
arm-wise legal two-sided word and finite guard receipts. -/
theorem perron_of_rooted (p : Profile) (s : Int → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3)
    (fixed : ∀ z d, rootAt p z = some d → (s z).val = d)
    (bans : ArmAvoidance p (fun z ↦ (s z).val))
    (long : Bool) (ne : ∀ b ∈ p.bans, b ≠ [])
    (closed : ∀ b ∈ p.bans, b.reverse ∈ p.bans)
    (seamLaw : ∀ u v, Avoids p u → Avoids p v → Avoids p (seam long u v))
    (hcap : (18/5 : ℚ) ≤ p.cap)
    (receipts : ∀ k : Int, k ≠ 0 → ∃ enc, replay p (regionalCase k) enc = true)
    (t : ℝ) (hcenter : (3 : ℝ) + value 0 (outwardLeft s 0) + value 0 (outwardRight s 0) = t)
    (ht : (p.cap : ℝ) ≤ t) :
    t ∈ ternaryPerronSpectrum := by
  have right (n : Nat) : Avoids p (natPrefix (outwardRight s 0) n) := by
    rw [natPrefix_right_window]
    apply avoids_window
    intro j b hj _ hb
    exact bans j b hb (Or.inr (by omega))
  have leftRev (n : Nat) : Avoids p (natPrefix (outwardLeft s 0) n).reverse := by
    rw [natPrefix_left_window]
    apply avoids_window
    intro j b _ hj hb
    exact bans j b hb (Or.inl (by omega))
  have left (n : Nat) : Avoids p (natPrefix (outwardLeft s 0) n) := by
    simpa using avoids_reverse p _ closed ne (leftRev n)
  refine ⟨spliceDigits (long := long) (outwardLeft s 0) (outwardRight s 0), ?_, ?_⟩
  · intro n
    exact spliceDigits_le (long := long) _ _ n (fun _ ↦ hs _) (fun _ ↦ hs _)
  · exact splice_realizes_from_rooted p s hs fixed bans long ne
      (fun k ↦ seamLaw _ _ (right (radius k)) (left (radius (k+1))))
      hcap receipts t hcenter ht

#print axioms perron_of_rooted
def totalReplay (p : Profile) (enc : Option Int → String) : Bool :=
  replay p none (enc none) &&
    ((List.range 41).filter (· != 20)).all (fun i ↦
      let k : Int := (i : Int) - 20
      replay p (some k) (enc (some k)))

theorem receipts_of_totalReplay (p : Profile) (enc : Option Int → String)
    (h : totalReplay p enc = true) (k : Int) (hk : k ≠ 0) :
    ∃ text, replay p (regionalCase k) text = true := by
  have pair := Bool.and_eq_true_iff.mp h
  by_cases hn : -20 ≤ k ∧ k ≤ 20
  · have hcast : (((k+20).toNat : ℕ) : Int) = k+20 := Int.toNat_of_nonneg (by omega)
    have hm : (k+20).toNat ∈ (List.range 41).filter (· != 20) := by
      apply List.mem_filter.mpr
      exact ⟨List.mem_range.mpr (by omega), by simp; omega⟩
    have hc := List.all_eq_true.mp pair.2 (k+20).toNat hm
    rw [regionalCase, if_pos hn]
    exact ⟨enc (some k), by simpa [hcast] using hc⟩
  · rw [regionalCase, if_neg hn]
    exact ⟨enc none,pair.1⟩

def fixtureLookup (data : List (Option Int × String)) (k : Option Int) : String :=
  ((data.find? (fun row ↦ row.1 == k)).map Prod.snd).getD ""

#eval totalReplay r7 (fixtureLookup r7Cases)
#eval totalReplay w13 (fixtureLookup w13Cases)

theorem r7_perron_of_rooted (s : Int → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3)
    (fixed : ∀ z d, rootAt r7 z = some d → (s z).val = d)
    (bans : ArmAvoidance r7 (fun z ↦ (s z).val))
    (receipt : totalReplay r7 (fixtureLookup r7Cases) = true)
    (t : ℝ) (height : (3 : ℝ) + value 0 (outwardLeft s 0) + value 0 (outwardRight s 0) = t)
    (ht : (r7.cap : ℝ) ≤ t) : t ∈ ternaryPerronSpectrum := by
  apply perron_of_rooted r7 s hs fixed bans false
  · simp [r7]
  · intro b hb
    simp [r7] at hb
    rcases hb with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel
  · exact r7_seam
  · decide +kernel
  · exact receipts_of_totalReplay _ _ receipt
  · exact height
  · exact ht

theorem w13_perron_of_rooted (s : Int → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3)
    (fixed : ∀ z d, rootAt w13 z = some d → (s z).val = d)
    (bans : ArmAvoidance w13 (fun z ↦ (s z).val))
    (receipt : totalReplay w13 (fixtureLookup w13Cases) = true)
    (t : ℝ) (height : (3 : ℝ) + value 0 (outwardLeft s 0) + value 0 (outwardRight s 0) = t)
    (ht : (w13.cap : ℝ) ≤ t) : t ∈ ternaryPerronSpectrum := by
  apply perron_of_rooted w13 s hs fixed bans true
  · simp [w13]
  · intro b hb
    simp [w13] at hb
    rcases hb with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel
  · exact w13_seam
  · decide +kernel
  · exact receipts_of_totalReplay _ _ receipt
  · exact height
  · exact ht

#print axioms receipts_of_totalReplay
#print axioms r7_perron_of_rooted
#print axioms w13_perron_of_rooted
end Berstein.Splice20

