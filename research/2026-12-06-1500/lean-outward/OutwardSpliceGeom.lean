import GuardSpliceRealization20
import OutwardPad

/-! Index geometry adapted from `GuardSpliceRealization20`. Only the padding
selector and the 64-digit separator change. The original window comparison
and local heights are reused unchanged. -/
namespace Berstein.OutwardSplice
open HallRay.ContinuedFraction Berstein.OutwardGuard Berstein.Splice20

def radius (k : Nat) : Nat := 20 + 2*k
def blockLength (k : Nat) : Nat := 2*radius k + 67
def start (k : Nat) : Nat := 2*k*k + 105*k
def mark (k : Nat) : Nat := start k + radius k + 1
theorem start_succ (k : Nat) : start (k+1) = start k + blockLength k := by
  unfold start blockLength radius
  ring
theorem mark_ge (k : Nat) : k ≤ mark k := by
  unfold mark start radius
  omega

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


def copied (u : Nat → PartialQuotient) (k : Nat) : Word :=
  (List.range (radius k)).map u

def paddedBlock (u v : Nat → PartialQuotient) (k : Nat) : Word :=
  let a := copied u k
  let b := copied v k
  [pq (outwardPad (a.map Subtype.val))] ++ a.reverse ++ [pq 3] ++ b ++
    [pq (outwardPad (b.map Subtype.val))] ++ List.replicate 64 (pq 2)

def spliceDigits (u v : Nat → PartialQuotient) (n : Nat) : PartialQuotient :=
  let k := owner n
  ((paddedBlock u v k)[n-start k]?).getD (pq 2)

theorem copied_length (u : Nat → PartialQuotient) (k : Nat) :
    (copied u k).length = radius k := by simp [copied]

theorem paddedBlock_length (u v : Nat → PartialQuotient) (k : Nat) :
    (paddedBlock u v k).length = blockLength k := by
  simp [paddedBlock,copied_length,blockLength]
  omega

theorem pad_le (a : List Nat) : (pq (outwardPad a)).val ≤ 3 := by
  unfold outwardPad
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
  have hr : radius k + 1 = ([pq (outwardPad ((copied u k).map Subtype.val))] ++ (copied u k).reverse).length := by
    simp [copied_length, Nat.add_comm]
  rw [hr]
  simp only [paddedBlock, List.append_assoc]
  -- Read immediately after the left pad and the left copied arm.
  rw [← List.append_assoc ([pq (outwardPad ((copied u k).map Subtype.val))]) (copied u k).reverse]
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
  have he : radius k - j - [pq (outwardPad ((copied u k).map Subtype.val))].length + j + 1 =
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
  let p := [pq (outwardPad (a.map Subtype.val))] ++ a.reverse ++ [pq 3]
  let q := [pq (outwardPad (b.map Subtype.val))] ++ List.replicate 64 (pq 2)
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
    (n = mark k ∧ Matches (spliceDigits u v) n N (pq 3) u v) ∨
    (∃ j < N, Matches (spliceDigits u v) n N (u j) (fun l => u (j+1+l)) (toward u v j)) ∨
    (∃ j < N, Matches (spliceDigits u v) n N (v j) (toward v u j) (fun l => v (j+1+l))) := by
  obtain ⟨hNk,hleft,hright⟩ := marked_window_inside N n k hfar hnear₁ hnear₂
  have hmark : mark k = start k + radius k + 1 := rfl
  rcases lt_trichotomy n (mark k) with hlt | he | hgt
  · right; left
    let j := mark k-1-n
    have hj : j < radius k := by dsimp [j]; omega
    have hn : n = mark k-1-j := by dsimp [j]; omega
    refine ⟨j, by dsimp [j]; omega, ?_, ?_, ?_⟩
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
    refine ⟨he, ?_⟩
    rw [he]
    exact splice_matches_mark u v k N (by unfold radius; omega)
  · right; right
    let j := n-1-mark k
    have hj : j < radius k := by dsimp [j]; omega
    have hn : n = mark k+1+j := by dsimp [j]; omega
    refine ⟨j, by dsimp [j]; omega, ?_, ?_, ?_⟩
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


#print axioms splice_matches_mark
#print axioms splice_matches_near_mark
end Berstein.OutwardSplice


namespace Berstein.OutwardSplice
open HallRay.ContinuedFraction Berstein.OutwardGuard Berstein.Splice20

def leftPart (u : Nat → PartialQuotient) (k : Nat) : Word :=
  [pq (outwardPad ((copied u k).map Subtype.val))] ++ (copied u k).reverse

def rightPart (v : Nat → PartialQuotient) (k : Nat) : Word :=
  copied v k ++ [pq (outwardPad ((copied v k).map Subtype.val))] ++ List.replicate 64 (pq 2)

def between (u v : Nat → PartialQuotient) (k : Nat) : Word := rightPart v k ++ leftPart u (k+1)

theorem leftPart_len (u : Nat → PartialQuotient) (k : Nat) :
    (leftPart u k).length = radius k + 1 := by simp [leftPart,copied_length,Nat.add_comm]

theorem rightPart_len (v : Nat → PartialQuotient) (k : Nat) :
    (rightPart v k).length = radius k + 65 := by simp [rightPart,copied_length]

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

theorem pq_pad_value (u : List Nat) : (pq (outwardPad u)).val = outwardPad u := by
  unfold outwardPad; split <;> decide



def natPrefix (u : Nat → PartialQuotient) (n : Nat) : List Nat :=
  (List.range n).map (fun i ↦ (u i).val)

theorem between_map (u v : Nat → PartialQuotient) (k : Nat) :
    (between u v k).map Subtype.val =
      mixedSeam (natPrefix v (radius k)) (natPrefix u (radius (k+1))) := by
  simp [between,rightPart,leftPart,copied,natPrefix,mixedSeam,sep64,List.map_map,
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
    chronological (spliceDigits u v) (n-20) 41 <:+: (between u v k).map Subtype.val := by
  let w := (between u v k).map Subtype.val
  let i := n-20-(mark k+1)
  have hi : i+41 ≤ w.length := by
    simp only [w,List.length_map,between_len]
    dsimp [i]
    omega
  have eq : chronological (spliceDigits u v) (n-20) 41 = (w.drop i).take 41 := by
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
      have hv : mark k + 1 + (i + q) = n - 20 + q := by dsimp [i]; omega
      simp only [chronological, List.getElem_map,List.getElem_range,List.getElem_take,
        List.getElem_drop,w]
      rw [← hv, ← he]
      rfl
  rw [eq]
  exact (List.take_prefix 41 (w.drop i)).isInfix.trans (List.drop_suffix i w).isInfix




#print axioms chronological_infix
end Berstein.OutwardSplice
