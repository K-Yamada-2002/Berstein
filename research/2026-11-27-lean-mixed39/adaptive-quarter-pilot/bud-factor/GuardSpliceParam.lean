import GuardSpliceRealization20

/-! Parameterize the single-digit pad and replicated 13-digit separator.
The index geometry, radius-20 guard replay and Perron definitions are reused
from GuardSpliceRealization20. No assumptions about table closure appear here. -/
namespace Berstein.SpliceParam
open HallRay.ContinuedFraction Berstein.GuardCases Berstein.GuardTree
open Berstein.Splice20
open Berstein.Pad20 (avoids_iff_infix avoids_reverse)

structure Padding where
  pad : List Nat → Nat
  pad_range : ∀ w, 1 ≤ pad w ∧ pad w ≤ 3
  separator : Nat
  separator_range : 1 ≤ separator ∧ separator ≤ 3

def seam (scheme : Padding) (u v : List Nat) : List Nat :=
  ((u ++ [scheme.pad u]) ++ List.replicate 13 scheme.separator) ++ ([scheme.pad v] ++ v.reverse)

variable {scheme : Padding}

def paddedBlock (u v : Nat → PartialQuotient) (k : Nat) : Word :=
  let a := copied u k
  let b := copied v k
  [pq (scheme.pad (a.map Subtype.val))] ++ a.reverse ++ [pq 3] ++ b ++
    [pq (scheme.pad (b.map Subtype.val))] ++ List.replicate 13 (pq scheme.separator)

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
  let q := [pq (scheme.pad (b.map Subtype.val))] ++ List.replicate 13 (pq scheme.separator)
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
  copied v k ++ [pq (scheme.pad ((copied v k).map Subtype.val))] ++ List.replicate 13 (pq scheme.separator)

def between (u v : Nat → PartialQuotient) (k : Nat) : Word := rightPart (scheme := scheme) v k ++ leftPart (scheme := scheme) u (k+1)

theorem leftPart_len (u : Nat → PartialQuotient) (k : Nat) :
    (leftPart (scheme := scheme) u k).length = radius k + 1 := by simp [leftPart,copied_length,Nat.add_comm]

theorem rightPart_len (v : Nat → PartialQuotient) (k : Nat) :
    (rightPart (scheme := scheme) v k).length = radius k + 14 := by simp [rightPart,copied_length]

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
    (hl : mark k < n-20) (hr : n+20 < mark (k+1)) :
    chronological (spliceDigits (scheme := scheme) u v) (n-20) 41 <:+: (between (scheme := scheme) u v k).map Subtype.val := by
  let w := (between (scheme := scheme) u v k).map Subtype.val
  let i := n-20-(mark k+1)
  have hi : i+41 ≤ w.length := by
    simp only [w,List.length_map,between_len]
    dsimp [i]
    omega
  have eq : chronological (spliceDigits (scheme := scheme) u v) (n-20) 41 = (w.drop i).take 41 := by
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
    (hseam : ∀ k, Avoids p (seam scheme (natPrefix v (radius k)) (natPrefix u (radius (k+1))))) :
    Avoids p ((natPrefix (backward (spliceDigits (scheme := scheme) u v) n) 20).reverse ++
        (spliceDigits (scheme := scheme) u v n).val :: natPrefix (forward (spliceDigits (scheme := scheme) u v) n) 20) := by
  rw [chronological_window _ _ (by omega)]
  obtain ⟨k,hl,hr⟩ := find_between n hn hm
  have hf := chronological_infix (scheme := scheme) u v n k hl hr
  have hb := hseam k
  rw [← between_map] at hb
  apply (avoids_iff_infix p _ ne).2
  intro b hban hi
  exact (avoids_iff_infix p _ ne).1 hb b hban (hi.trans hf)

theorem splice_realizes_from_rooted (p : Profile) (s : Int → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3)
    (fixed : ∀ z d, rootAt p z = some d → (s z).val = d)
    (bans : ArmAvoidance p (fun z ↦ (s z).val))
    (scheme : Padding) (ne : ∀ b ∈ p.bans, b ≠ [])
    (seams : ∀ k, Avoids p (seam scheme (natPrefix (outwardRight s 0) (radius k))
      (natPrefix (outwardLeft s 0) (radius (k+1)))))
    (hcap : (18/5 : ℚ) ≤ p.cap)
    (receipts : ∀ k : Int, k ≠ 0 → ∃ enc, replay p (regionalCase k) enc = true)
    (t : ℝ) (hcenter : (3 : ℝ) + value 0 (outwardLeft s 0) + value 0 (outwardRight s 0) = t)
    (ht : (p.cap : ℝ) ≤ t) :
    Filter.limsup (oneSidedHeight (spliceDigits (scheme := scheme) (outwardLeft s 0) (outwardRight s 0)))
      Filter.atTop = t := by
  let u := outwardLeft s 0
  let v := outwardRight s 0
  let mixed := spliceDigits (scheme := scheme) u v
  have h0 : s 0 = pq 3 := Subtype.ext (fixed 0 3 (by simp [rootAt]))
  apply limsup_of_guard_receipts p mixed u v (pq 3)
    (fun n ↦ spliceDigits_le (scheme := scheme) u v n (fun _ ↦ hs _) (fun _ ↦ hs _))
    hcap t ht (by exact hcenter)
    (fun N k hN ↦ splice_matches_mark (scheme := scheme) u v k N hN)
  refine ⟨start 20 + 20, ?_⟩
  intro n hn hnot h3
  change (spliceDigits (scheme := scheme) u v n).val = 3 at h3
  have hn41 : 41 ≤ n := by
    have h : 41 ≤ start 20 + 20 := by decide
    omega
  by_cases hm : ∃ k, n ≤ mark k + 20 ∧ mark k ≤ n + 20
  · obtain ⟨k,hn1,hn2⟩ := hm
    rcases splice_matches_near_mark (scheme := scheme) u v n 20 k hn hn1 hn2 with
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
    have legal := legal_away (scheme := scheme) p u v n hn41 hm ne seams
    have hf := wordOf_prefix_infix (backward mixed n) (forward mixed n) a b 20 ha hb
    have hw : Avoids p (wordOf (pref (backward mixed n) 20) (pref (forward mixed n) 20)) := by
      simpa [wordOf,natPrefix,pref,mixed,h3,List.map_map,Function.comp_def] using legal
    exact (avoids_iff_infix p _ ne).2
      (fun x hx hi ↦ (avoids_iff_infix p _ ne).1 hw x hx (hi.trans hf))

theorem perron_of_rooted (p : Profile) (s : Int → PartialQuotient)
    (hs : ∀ z, (s z).val ≤ 3)
    (fixed : ∀ z d, rootAt p z = some d → (s z).val = d)
    (bans : ArmAvoidance p (fun z ↦ (s z).val))
    (scheme : Padding) (ne : ∀ b ∈ p.bans, b ≠ [])
    (closed : ∀ b ∈ p.bans, b.reverse ∈ p.bans)
    (seamLaw : ∀ u v, Avoids p u → Avoids p v → Avoids p (seam scheme u v))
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
  refine ⟨spliceDigits (scheme := scheme) (outwardLeft s 0) (outwardRight s 0), ?_, ?_⟩
  · intro n
    exact spliceDigits_le (scheme := scheme) _ _ n (fun _ ↦ hs _) (fun _ ↦ hs _)
  · exact splice_realizes_from_rooted p s hs fixed bans scheme ne
      (fun k ↦ seamLaw _ _ (right (radius k)) (left (radius (k+1))))
      hcap receipts t hcenter ht

#print axioms splice_matches_mark
#print axioms splice_matches_near_mark
#print axioms legal_away
#print axioms splice_realizes_from_rooted
#print axioms perron_of_rooted
end Berstein.SpliceParam
