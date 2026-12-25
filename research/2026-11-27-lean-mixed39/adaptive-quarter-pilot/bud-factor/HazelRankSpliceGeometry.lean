import GuardSpliceParam
import HazelRankPad

/-! Fixed-length widening copies for radius-34 guards, one pad per arm
and a 70-digit separator. Adapted from the previously verified shared
splice geometry; the directional extended language is handled separately. -/
namespace Berstein.RankSplice34
open HallRay.ContinuedFraction Berstein.GuardCases Berstein.GuardTree
open Berstein.Splice20
open Berstein.Pad20 (avoids_iff_infix avoids_reverse)
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def radius (k : Nat) : Nat := 70 + 2*k
def blockLength (k : Nat) : Nat := 2*radius k+73
def start (k : Nat) : Nat := 2*k*k+211*k
def mark (k : Nat) : Nat := start k+radius k+1

theorem start_succ (k : Nat) : start (k+1) = start k+blockLength k := by
  unfold start blockLength radius
  ring

theorem mark_gap (k : Nat) : mark (k+1) = mark k+(4*k+215) := by
  rw [mark,start_succ]
  unfold mark blockLength radius
  omega

theorem mark_ge (k : Nat) : k≤mark k := by unfold mark start radius; omega

theorem mark_strict : StrictMono mark := by
  apply strictMono_nat_of_lt_succ
  intro k
  rw [mark_gap]
  omega

def copied (u : Nat → PartialQuotient) (k : Nat) : Word :=
  (List.range (radius k)).map u

theorem copied_length (u : Nat → PartialQuotient) (k : Nat) :
    (copied u k).length = radius k := by simp [copied]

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



theorem chronological_window (s : Nat → PartialQuotient) (n : Nat) (hn : 34 ≤ n) :
    (natPrefix (backward s n) 34).reverse ++ (s n).val :: natPrefix (forward s n) 34 =
    chronological s (n-34) 69 := by
  apply List.ext_getElem
  · simp [natPrefix,chronological]
  · intro i hi hright
    have h6 : (natPrefix (backward s n) 34).length = 34 := by simp [natPrefix]
    have hrev : ((natPrefix (backward s n) 34).reverse).length = 34 := by simp [h6]
    have hi13 : i < 69 := by simpa [chronological] using hright
    by_cases hm : i < 34
    · rw [List.getElem_append_left (by omega)]
      have hi' : i < (natPrefix (backward s n) 34).length := by omega
      simp only [List.getElem_reverse, natPrefix, List.length_map, List.length_range,
        List.getElem_map, List.getElem_range, chronological, backward]
      congr 2
      omega
    · rw [List.getElem_append_right (by omega)]
      by_cases hzero : i = 34
      · subst i
        simp [hrev,chronological,show n-34+34 = n by omega]
      · have hip : i-34 = (i-35)+1 := by omega
        simp only [hrev, chronological, List.getElem_map, List.getElem_range]
        have hin : i - 34 < ((s n).val :: natPrefix (forward s n) 34).length := by
          simp [natPrefix]; omega
        apply Option.some.inj
        rw [← List.getElem?_eq_getElem hin, hip]
        have hik : i-35 < 34 := by omega
        simp only [List.getElem?_cons_succ, natPrefix, List.getElem?_map,
          List.getElem?_range hik, Option.map_some, forward]
        rw [show n + 1 + (i - 35) = n - 34 + i by omega]

theorem find_between (n : Nat) (hn : 69 ≤ n)
    (h : ¬ ∃ k, n ≤ mark k + 34 ∧ mark k ≤ n+34) :
    ∃ k, mark k < n-34 ∧ n+34 < mark (k+1) := by
  let j := owner (n-34)
  have hj := owner_interval (n-34)
  change start j ≤ n-34 ∧ n-34 < start (j+1) at hj
  have out (j : Nat) : mark j < n-34 ∨ n+34 < mark j := by
    by_contra! hu
    exact h ⟨j,by omega, by omega⟩
  rcases out j with hjm | hjm
  · refine ⟨j,hjm,(out (j+1)).resolve_left ?_⟩
    have := (mark_in_block (j+1)).1
    omega
  · have hpos : j ≠ 0 := by
      intro he
      rw [he] at hjm
      have h0 : mark 0 = 71 := by decide
      omega
    refine ⟨j-1,?_,?_⟩
    · have hh := (mark_in_block (j-1)).2
      rw [show j-1+1 = j by omega] at hh
      omega
    · rwa [show j-1+1 = j by omega]

structure Padding where
  pad : List Nat → Nat
  pad_range : ∀ w, 1 ≤ pad w ∧ pad w ≤ 3
  separator : Nat
  separator_range : 1 ≤ separator ∧ separator ≤ 3

def seam (scheme : Padding) (u v : List Nat) : List Nat :=
  ((u ++ [scheme.pad u]) ++ List.replicate 70 scheme.separator) ++ ([scheme.pad v] ++ v.reverse)

variable {scheme : Padding}

def paddedBlock (u v : Nat → PartialQuotient) (k : Nat) : Word :=
  let a := copied u k
  let b := copied v k
  [pq (scheme.pad (a.map Subtype.val))] ++ a.reverse ++ [pq 3] ++ b ++
    [pq (scheme.pad (b.map Subtype.val))] ++ List.replicate 70 (pq scheme.separator)

def spliceDigits (u v : Nat → PartialQuotient) (n : Nat) : PartialQuotient :=
  let k := owner n
  ((paddedBlock (scheme := scheme) u v k)[n-start k]?).getD (pq 2)

theorem paddedBlock_length (u v : Nat → PartialQuotient) (k : Nat) :
    (paddedBlock (scheme := scheme) u v k).length = blockLength k := by
  simp [paddedBlock,copied_length,blockLength]
  omega

theorem separator_le : (pq scheme.separator).val ≤ 3 := by
  change max 1 scheme.separator ≤ 3
  exact max_le (by decide) scheme.separator_range.2

theorem pq_separator_value : (pq scheme.separator).val = scheme.separator := by
  change max 1 scheme.separator = scheme.separator
  exact max_eq_right scheme.separator_range.1

theorem pad_le (a : List Nat) : (pq (scheme.pad a)).val ≤ 3 := by
  change max 1 (scheme.pad a) ≤ 3
  exact max_le (by decide) (scheme.pad_range a).2

theorem spliceDigits_le (u v : Nat → PartialQuotient) (n : Nat)
    (hu : ∀ k, (u k).val ≤ 3) (hv : ∀ k, (v k).val ≤ 3) :
    (spliceDigits (scheme := scheme) u v n).val ≤ 3 := by
  unfold spliceDigits
  dsimp only
  cases h : (paddedBlock (scheme := scheme) u v (owner n))[n-start (owner n)]? with
  | none => decide
  | some d =>
    have hmem := List.mem_of_getElem? h
    change d.val ≤ 3
    simp [paddedBlock] at hmem
    rcases hmem with h | h | h | h | h | h
    · subst d; exact pad_le (scheme := scheme) _
    · obtain ⟨i,hi,rfl⟩ := List.mem_map.mp h; exact hu i
    · subst d; decide
    · obtain ⟨i,hi,rfl⟩ := List.mem_map.mp h; exact hv i
    · subst d; exact pad_le (scheme := scheme) _
    · subst d; exact separator_le (scheme := scheme)

theorem spliceDigits_at_offset (u v : Nat → PartialQuotient) (k i : Nat) (hi : i < blockLength k) :
    spliceDigits (scheme := scheme) u v (start k+i) = ((paddedBlock (scheme := scheme) u v k)[i]?).getD (pq 2) := by
  have hk : owner (start k+i) = k := by
    apply owner_unique
    · omega
    · rw [start_succ]; omega
  unfold spliceDigits
  simp [hk]

theorem spliceDigits_at_mark (u v : Nat → PartialQuotient) (k : Nat) :
    spliceDigits (scheme := scheme) u v (mark k) = pq 3 := by
  rw [show mark k = start k + (radius k + 1) by unfold mark; omega]
  have hi : radius k + 1 < blockLength k := by unfold blockLength; omega
  rw [spliceDigits_at_offset (scheme := scheme) u v k _ hi]
  have hr : radius k + 1 = ([pq (scheme.pad ((copied u k).map Subtype.val))] ++ (copied u k).reverse).length := by
    simp [copied_length, Nat.add_comm]
  rw [hr]
  simp only [paddedBlock, List.append_assoc]
  -- Read immediately after the left pad and the left copied arm.
  rw [← List.append_assoc ([pq (scheme.pad ((copied u k).map Subtype.val))]) (copied u k).reverse]
  rw [List.getElem?_append_right (by omega)]
  simp

theorem spliceDigits_left (u v : Nat → PartialQuotient) (k j : Nat) (hj : j < radius k) :
    spliceDigits (scheme := scheme) u v (mark k-1-j) = u j := by
  have hoff : mark k-1-j = start k+(radius k-j) := by unfold mark; omega
  have hi : radius k-j < blockLength k := by unfold blockLength; omega
  rw [hoff, spliceDigits_at_offset (scheme := scheme) u v k _ hi]
  simp only [paddedBlock,List.append_assoc]
  rw [List.getElem?_append_right (by simp; omega)]
  rw [List.getElem?_append_left (by simp [copied_length]; omega)]
  have he : radius k - j - [pq (scheme.pad ((copied u k).map Subtype.val))].length + j + 1 =
      (copied u k).length := by simp [copied_length]; omega
  rw [List.getElem?_reverse' he]
  simp [copied,List.getElem?_range hj]

theorem spliceDigits_right (u v : Nat → PartialQuotient) (k j : Nat) (hj : j < radius k) :
    spliceDigits (scheme := scheme) u v (mark k+1+j) = v j := by
  have hoff : mark k+1+j = start k+(radius k+2+j) := by unfold mark; omega
  have hi : radius k+2+j < blockLength k := by unfold blockLength; omega
  rw [hoff, spliceDigits_at_offset (scheme := scheme) u v k _ hi]
  let a := copied u k
  let b := copied v k
  let p := [pq (scheme.pad (a.map Subtype.val))] ++ a.reverse ++ [pq 3]
  let q := [pq (scheme.pad (b.map Subtype.val))] ++ List.replicate 70 (pq scheme.separator)
  have hword : paddedBlock (scheme := scheme) u v k = p ++ (b ++ q) := by
    simp [paddedBlock,p,q,a,b,List.append_assoc]
  rw [hword]
  have hp : p.length = radius k+2 := by simp [p,a,copied_length]
  rw [List.getElem?_append_right (by rw [hp]; omega)]
  rw [show radius k+2+j-p.length = j by rw [hp]; omega]
  rw [List.getElem?_append_left (by simpa [b,copied_length] using hj)]
  simp [b,copied,List.getElem?_range hj]

theorem splice_matches_mark (u v : Nat → PartialQuotient) (k N : Nat) (hN : N ≤ radius k) :
    Matches (spliceDigits (scheme := scheme) u v) (mark k) N (pq 3) u v := by
  refine ⟨spliceDigits_at_mark (scheme := scheme) u v k,?_,?_⟩
  · apply List.map_congr_left
    intro j hj
    exact spliceDigits_left (scheme := scheme) u v k j ((List.mem_range.mp hj).trans_le hN)
  · apply List.map_congr_left
    intro j hj
    exact spliceDigits_right (scheme := scheme) u v k j ((List.mem_range.mp hj).trans_le hN)

theorem splice_matches_near_mark (u v : Nat → PartialQuotient) (n N k : Nat)
    (hfar : start N + N ≤ n) (hnear₁ : n ≤ mark k + N) (hnear₂ : mark k ≤ n + N) :
    (n = mark k ∧ Matches (spliceDigits (scheme := scheme) u v) n N (pq 3) u v) ∨
    (∃ j < N, Matches (spliceDigits (scheme := scheme) u v) n N (u j) (fun l => u (j+1+l)) (toward u v j)) ∨
    (∃ j < N, Matches (spliceDigits (scheme := scheme) u v) n N (v j) (toward v u j) (fun l => v (j+1+l))) := by
  obtain ⟨hNk,hleft,hright⟩ := marked_window_inside N n k hfar hnear₁ hnear₂
  have hmark : mark k = start k + radius k + 1 := rfl
  rcases lt_trichotomy n (mark k) with hlt | he | hgt
  · right; left
    let j := mark k-1-n
    have hj : j < radius k := by dsimp [j]; omega
    have hn : n = mark k-1-j := by dsimp [j]; omega
    refine ⟨j, by dsimp [j]; omega, ?_, ?_, ?_⟩
    · rw [hn]; exact spliceDigits_left (scheme := scheme) u v k j hj
    · apply List.map_congr_left
      intro l hl
      have hl' := List.mem_range.mp hl
      have hidx : n-1-l = mark k-1-(j+1+l) := by omega
      unfold backward
      rw [hidx]
      exact spliceDigits_left (scheme := scheme) u v k _ (by omega)
    · apply List.map_congr_left
      intro l hl
      have hl' := List.mem_range.mp hl
      unfold forward
      by_cases h₁ : l < j
      · rw [show n+1+l = mark k-1-(j-1-l) by omega]
        simpa only [toward,h₁,if_true] using spliceDigits_left (scheme := scheme) u v k (j-1-l) (by omega)
      · by_cases h₂ : l = j
        · rw [show n+1+l = mark k by omega]
          simpa only [toward,h₁,h₂,lt_irrefl,if_false,if_true] using spliceDigits_at_mark (scheme := scheme) u v k
        · rw [show n+1+l = mark k+1+(l-j-1) by omega]
          simpa only [toward,h₁,h₂,if_false] using spliceDigits_right (scheme := scheme) u v k (l-j-1) (by omega)
  · left
    refine ⟨he, ?_⟩
    rw [he]
    exact splice_matches_mark (scheme := scheme) u v k N (by unfold radius; omega)
  · right; right
    let j := n-1-mark k
    have hj : j < radius k := by dsimp [j]; omega
    have hn : n = mark k+1+j := by dsimp [j]; omega
    refine ⟨j, by dsimp [j]; omega, ?_, ?_, ?_⟩
    · rw [hn]; exact spliceDigits_right (scheme := scheme) u v k j hj
    · apply List.map_congr_left
      intro l hl
      have hl' := List.mem_range.mp hl
      unfold backward
      by_cases h₁ : l < j
      · rw [show n-1-l = mark k+1+(j-1-l) by omega]
        simpa only [toward,h₁,if_true] using spliceDigits_right (scheme := scheme) u v k (j-1-l) (by omega)
      · by_cases h₂ : l = j
        · rw [show n-1-l = mark k by omega]
          simpa only [toward,h₁,h₂,lt_irrefl,if_false,if_true] using spliceDigits_at_mark (scheme := scheme) u v k
        · rw [show n-1-l = mark k-1-(l-j-1) by omega]
          simpa only [toward,h₁,h₂,if_false] using spliceDigits_left (scheme := scheme) u v k (l-j-1) (by omega)
    · apply List.map_congr_left
      intro l hl
      have hl' := List.mem_range.mp hl
      unfold forward
      rw [show n+1+l = mark k+1+(j+1+l) by omega]
      exact spliceDigits_right (scheme := scheme) u v k _ (by omega)



def leftPart (u : Nat → PartialQuotient) (k : Nat) : Word :=
  [pq (scheme.pad ((copied u k).map Subtype.val))] ++ (copied u k).reverse

def rightPart (v : Nat → PartialQuotient) (k : Nat) : Word :=
  copied v k ++ [pq (scheme.pad ((copied v k).map Subtype.val))] ++ List.replicate 70 (pq scheme.separator)

def between (u v : Nat → PartialQuotient) (k : Nat) : Word := rightPart (scheme := scheme) v k ++ leftPart (scheme := scheme) u (k+1)

theorem leftPart_len (u : Nat → PartialQuotient) (k : Nat) :
    (leftPart (scheme := scheme) u k).length = radius k + 1 := by simp [leftPart,copied_length,Nat.add_comm]

theorem rightPart_len (v : Nat → PartialQuotient) (k : Nat) :
    (rightPart (scheme := scheme) v k).length = radius k + 71 := by simp [rightPart,copied_length]

theorem between_len (u v : Nat → PartialQuotient) (k : Nat) :
    (between (scheme := scheme) u v k).length = mark (k+1) - (mark k + 1) := by
  simp only [between,List.length_append,leftPart_len,rightPart_len]
  rw [show mark (k+1) = start k + blockLength k + radius (k+1) + 1
    by rw [mark,start_succ]]
  unfold mark blockLength
  omega

theorem paddedBlock_parts (u v : Nat → PartialQuotient) (k : Nat) :
    paddedBlock (scheme := scheme) u v k = (leftPart (scheme := scheme) u k ++ [pq 3]) ++ rightPart (scheme := scheme) v k := by
  simp [paddedBlock,leftPart,rightPart,List.append_assoc]

theorem between_get (u v : Nat → PartialQuotient) (k i : Nat)
    (hi : i < (between (scheme := scheme) u v k).length) :
    ((between (scheme := scheme) u v k)[i]?).getD (pq 2) = spliceDigits (scheme := scheme) u v (mark k+1+i) := by
  have hr := rightPart_len (scheme := scheme) v k
  have hl := leftPart_len (scheme := scheme) u (k+1)
  have hL : (leftPart (scheme := scheme) u k ++ [pq 3]).length = radius k + 2 := by
    simp [leftPart_len]
  unfold between
  by_cases he : i < (rightPart (scheme := scheme) v k).length
  · have hidx : mark k+1+i = start k + (radius k+2+i) := by unfold mark; omega
    have hoff : radius k + 2 + i < blockLength k := by unfold blockLength; omega
    rw [List.getElem?_append_left he, hidx, spliceDigits_at_offset (scheme := scheme) u v k _ hoff,
      paddedBlock_parts, List.getElem?_append_right (l₁ := leftPart (scheme := scheme) u k ++ [pq 3]) (by omega)]
    rw [show radius k + 2 + i - (leftPart (scheme := scheme) u k ++ [pq 3]).length = i by omega]
  · have hin : i - (rightPart (scheme := scheme) v k).length < (leftPart (scheme := scheme) u (k+1)).length := by
      simp only [between,List.length_append] at hi
      omega
    have hoff : i - (rightPart (scheme := scheme) v k).length < blockLength (k+1) := by
      unfold blockLength; omega
    have hidx : mark k+1+i = start (k+1) + (i-(rightPart (scheme := scheme) v k).length) := by
      rw [start_succ]; unfold mark blockLength; omega
    rw [List.getElem?_append_right (l₁ := rightPart (scheme := scheme) v k) (by omega), hidx,
      spliceDigits_at_offset (scheme := scheme) u v (k+1) _ hoff, paddedBlock_parts, List.append_assoc,
      List.getElem?_append_left (l₁ := leftPart (scheme := scheme) u (k+1)) hin]

theorem pq_pad_value (u : List Nat) : (pq (scheme.pad u)).val = scheme.pad u := by
  change max 1 (scheme.pad u) = scheme.pad u
  exact max_eq_right (scheme.pad_range u).1



theorem between_map (u v : Nat → PartialQuotient) (k : Nat) :
    (between (scheme := scheme) u v k).map Subtype.val =
      seam scheme (natPrefix v (radius k)) (natPrefix u (radius (k+1))) := by
  simp [between,rightPart,leftPart,copied,natPrefix,seam,List.map_map,
    List.map_reverse,Function.comp_def,pq_pad_value,pq_separator_value,List.append_assoc]


theorem chronological_infix (u v : Nat → PartialQuotient) (n k : Nat)
    (hl : mark k < n-34) (hr : n+34 < mark (k+1)) :
    chronological (spliceDigits (scheme := scheme) u v) (n-34) 69 <:+: (between (scheme := scheme) u v k).map Subtype.val := by
  let w := (between (scheme := scheme) u v k).map Subtype.val
  let i := n-34-(mark k+1)
  have hi : i+69 ≤ w.length := by
    simp only [w,List.length_map,between_len]
    dsimp [i]
    omega
  have eq : chronological (spliceDigits (scheme := scheme) u v) (n-34) 69 = (w.drop i).take 69 := by
    apply List.ext_getElem
    · simp only [chronological,List.length_map,List.length_range,List.length_take,List.length_drop]
      omega
    · intro q hq hqr
      have hix : i+q < (between (scheme := scheme) u v k).length := by
        simp only [chronological,List.length_map,List.length_range] at hq
        simp only [w,List.length_map] at hi
        omega
      have he := between_get (scheme := scheme) u v k (i+q) hix
      rw [List.getElem?_eq_getElem hix] at he
      have hv : mark k + 1 + (i + q) = n - 34 + q := by dsimp [i]; omega
      simp only [chronological, List.getElem_map,List.getElem_range,List.getElem_take,
        List.getElem_drop,w]
      rw [← hv, ← he]
      rfl
  rw [eq]
  exact (List.take_prefix 69 (w.drop i)).isInfix.trans (List.drop_suffix i w).isInfix




def padding : Padding :=
  ⟨Berstein.HazelRankPad.pad,
    fun w => Berstein.HazelRankPad.checked_pad_range (Berstein.HazelRankPad.context w),
    3,by decide⟩

#print axioms splice_matches_mark
#print axioms splice_matches_near_mark
#print axioms chronological_infix
end Berstein.RankSplice34
