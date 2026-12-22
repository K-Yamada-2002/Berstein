import AdaptiveBudInfiniteWords

namespace Berstein.AdaptiveBudTraceCheck
open Berstein.AdaptiveBudPacket
open HallRay.ContinuedFraction

theorem restriction_subset {i j : Nat} (hi : i < 15)
    (h : sides[i]!.restrictTo = (j:Int)) :
    j < 15 ∧ sides[j]!.restrictTo < 0 ∧
      ∀ d ∈ ([1,2,3]:List Nat), 0 ≤ sides[j]!.next[d-1]! →
        sides[j]!.next[d-1]! = sides[i]!.next[d-1]! := by
  have hc := (Bool.and_eq_true_iff.mp (List.all_eq_true.mp all_shapes_checked i
    (List.mem_range.mpr hi))).2
  unfold shapeRestrictCheck at hc
  dsimp only at hc
  rw [h] at hc
  simp only [Int.toNat_natCast] at hc
  simp at hc
  rcases hc with hbad|hc
  · omega
  · obtain ⟨⟨⟨⟨hj,_⟩,_⟩,hedges⟩,hrest⟩ := hc
    refine ⟨hj,by simpa using hrest,?_⟩
    intro d hd hp
    simp at hd
    rcases hd with rfl|rfl|rfl
    · rcases hedges.1 with h|h
      · have H : (0:Int) ≤ (sides[j]?.getD default).next[0]?.getD 0 := by simpa using hp
        omega
      · simpa using h
    · rcases hedges.2.1 with h|h
      · have H : (0:Int) ≤ (sides[j]?.getD default).next[1]?.getD 0 := by simpa using hp
        omega
      · simpa using h
    · rcases hedges.2.2 with h|h
      · have H : (0:Int) ≤ (sides[j]?.getD default).next[2]?.getD 0 := by simpa using hp
        omega
      · simpa using h

theorem walk_append (i : Nat) (u v : List Nat) :
    walk i (u++v) = (walk i u).bind (fun j => walk j v) := by
  induction u generalizing i with
  | nil => rfl
  | cons d ds ih =>
    simp only [List.cons_append,walk]
    split <;> simp_all

theorem restriction_walk {i j l : Nat} {w : List Nat} (hi : i < 15)
    (h : sides[i]!.restrictTo = (j:Int)) (hn : w ≠ []) (hw : walk j w = some l) :
    walk i w = some l := by
  cases w with
  | nil => contradiction
  | cons d ds =>
    unfold walk at hw
    split at hw
    · rename_i H
      have hc := H
      simp only [Bool.and_eq_true,decide_eq_true_eq] at H
      have hd : d ∈ ([1,2,3]:List Nat) := by simp; omega
      have he := (restriction_subset hi h).2.2 d hd H.2
      unfold walk
      rw [← he]
      rw [if_pos hc]
      exact hw
    · contradiction

theorem legal_append {i j l : Nat} {u v : List Nat}
    (hi : i < 15) (hu : legal i u j = true) (hv : legal j v l = true) :
    legal i (u++v) l = true := by
  unfold legal at hu hv ⊢
  cases Hu : walk i u with
  | none => simp [Hu] at hu
  | some k =>
    simp only [Hu,Bool.or_eq_true,decide_eq_true_eq] at hu
    have hk := walk_valid_state hi Hu
    rw [walk_append,Hu]
    simp only [Option.bind_some]
    rcases hu with rfl|hu
    · exact hv
    · by_cases H0 : v=[]
      · subst v
        simp only [walk,Bool.or_eq_true,decide_eq_true_eq] at hv
        rcases hv with rfl|hv
        · simp only [walk,hu,decide_true,Bool.or_true]
        · have H := (restriction_subset hk hu).2.1
          omega
      · cases Hv : walk j v with
        | none => simp [Hv] at hv
        | some p =>
          have Hp := restriction_walk hk hu H0 Hv
          rw [Hp]
          simpa only [Hv] using hv

theorem legal_no_ban_subword {i j : Nat} {w b : List Nat} (hi : i < 15)
    (hw : legal i w j = true) (hb : b ∈ bans) : ¬ b <:+: w := by
  intro h
  obtain ⟨u,v,rfl⟩ := h
  unfold legal at hw
  cases hwalk : walk i (u++b++v) with
  | none => simp only [hwalk] at hw; contradiction
  | some k =>
    have H := hwalk
    rw [show u++b++v=u++(b++v) by simp [List.append_assoc],walk_append] at H
    cases hu : walk i u with
    | none => simp [hu] at H
    | some j =>
      have hj := walk_valid_state hi hu
      have hno := List.all_eq_true.mp (List.all_eq_true.mp no_banned_walk j (List.mem_range.mpr hj)) b hb
      have hn : walk j b = none := by cases h : walk j b <;> simp_all
      simp [hu,walk_append,hn] at H

theorem accumulated_legal_from {rows : Array (List (Nat × Nat))} {seq : Nat → Node} {w : Nat → PairWords}
    (h0 : legal 0 (w 0).left (canonicalRow rows (seq 0).id).i = true ∧
      legal 0 (w 0).right (canonicalRow rows (seq 0).id).j = true)
    (hp : ∀ n, PairRel rows (seq n) (seq (n+1)) (w n) (w (n+1))) :
    ∀ n, legal 0 (w n).left (canonicalRow rows (seq n).id).i = true ∧
      legal 0 (w n).right (canonicalRow rows (seq n).id).j = true := by
  intro n
  induction n with
  | zero => exact h0
  | succ n ih =>
    have h := hp n
    let row := canonicalRow rows (seq n).id
    unfold PairRel at h
    obtain ⟨d,q,k,hdi,hdj,hk1,hk2,hL,hR,hg,hmID,_,_,_,_,_,hv⟩ := h
    have hs := rowId_structure hdi hdj (actualParity_lt row d) ⟨hk1,hk2⟩
    dsimp only at hs
    have hI : (canonicalRow rows (seq (n+1)).id).i = if k<0 then d.i else d.j := by
      unfold canonicalRow
      simp only
      rw [hmID]
      exact hs.2.1
    have hJ : (canonicalRow rows (seq (n+1)).id).j = if k<0 then d.j else d.i := by
      unfold canonicalRow
      simp only
      rw [hmID]
      exact hs.2.2.1
    have hLL := legal_append (by decide : 0<15) ih.1 hL
    have hRR := legal_append (by decide : 0<15) ih.2 hR
    rw [hI,hJ,hv]
    by_cases hk : k<0
    · exact ⟨by simpa [hk] using hLL,by simpa [hk] using hRR⟩
    · exact ⟨by simpa [hk] using hRR,by simpa [hk] using hLL⟩

theorem accumulated_legal {rows : Array (List (Nat × Nat))} {seq : Nat → Node} {w : Nat → PairWords}
    (hId : (seq 0).id=1593) (h0 : w 0=⟨leftRoot,rightRoot⟩)
    (hp : ∀ n, PairRel rows (seq n) (seq (n+1)) (w n) (w (n+1))) :
    ∀ n, legal 0 (w n).left (canonicalRow rows (seq n).id).i = true ∧
      legal 0 (w n).right (canonicalRow rows (seq n).id).j = true := by
  apply accumulated_legal_from _ hp
  rw [hId,h0]
  have hI : (canonicalRow rows 1593).i=3 := by norm_num [canonicalRow]
  have hJ : (canonicalRow rows 1593).j=4 := by norm_num [canonicalRow]
  rw [hI,hJ]
  decide +kernel

theorem GrowingWord.no_banned_stream (g : GrowingWord)
    (hban : ∀ n b, b∈bans → ¬b <:+: g.words n) :
    ∀ k b, b ∈ bans → ((List.range b.length).map (fun j => (g.stream (k+j)).val)) ≠ b := by
  intro k b hb h
  obtain ⟨n,hn⟩ := g.long_stage (k+b.length)
  have H : ((g.words n).drop k).take b.length = b := by
    rw [← h]
    apply List.ext_getElem
    · simp; omega
    · intro j h1 h2
      simp only [List.getElem_take,List.getElem_drop,List.getElem_map,List.getElem_range]
      exact (g.stream_prefix n (k+j) (by simp at h1; omega)).symm
  have hInf : ((g.words n).drop k).take b.length <:+: g.words n := by
    exact ⟨(g.words n).take k,((g.words n).drop k).drop b.length,by
      rw [List.append_assoc,List.take_append_drop,List.take_append_drop]⟩
  rw [H] at hInf
  exact hban n b hb hInf

#print axioms accumulated_legal
#print axioms GrowingWord.no_banned_stream
#print axioms legal_append
#print axioms legal_no_ban_subword
end Berstein.AdaptiveBudTraceCheck
