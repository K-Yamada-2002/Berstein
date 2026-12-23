import HazelInfiniteWords

namespace Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveHazelPacket
open HallRay.ContinuedFraction

abbrev bans := HazelChart.bans

theorem restriction_subset {i j : Nat} (hi : i < 42)
    (h : sides[i]!.restrictTo = some j) :
    j < 42 ∧ sides[j]!.restrictTo = none ∧
      ∀ d k, edge j d = some k → edge i d = some k := by
  have H := ExactTailChart.restriction_sound HazelChart.checked HazelChart.checked_shapes (state_size hi) h
  exact ⟨by simpa [HazelChart.n_states] using H.1,H.2.1,H.2.2.2.2.2⟩

theorem walk_append (i : Nat) (u v : List Nat) :
    walk i (u++v) = (walk i u).bind (fun j => walk j v) := by
  induction u generalizing i with
  | nil => rfl
  | cons d ds ih =>
    change (edge i d).bind (fun j => walk j (ds++v)) =
      ((edge i d).bind (fun j => walk j ds)).bind (fun j => walk j v)
    cases he : edge i d
    · simp
    · simp [ih]

theorem restriction_walk {i j l : Nat} {w : List Nat} (hi : i < 42)
    (h : sides[i]!.restrictTo = some j) (hn : w ≠ []) (hw : walk j w = some l) :
    walk i w = some l := by
  cases w with
  | nil => contradiction
  | cons d ds =>
    change (edge j d).bind (fun k => walk k ds) = some l at hw
    change (edge i d).bind (fun k => walk k ds) = some l
    cases he : edge j d with
    | none => simp [he] at hw
    | some k =>
      rw [(restriction_subset hi h).2.2 d k he]
      simpa [he] using hw

theorem legal_append {i j l : Nat} {u v : List Nat}
    (hi : i < 42) (hu : legal i u j = true) (hv : legal j v l = true) :
    legal i (u++v) l = true := by
  unfold legal at hu hv ⊢
  cases Hu : walk i u with
  | none => simp [Hu] at hu
  | some k =>
    simp only [Hu,Bool.or_eq_true,beq_iff_eq] at hu
    have hk := walk_valid_state hi Hu
    rw [walk_append,Hu]
    simp only [Option.bind_some]
    rcases hu with rfl|hu
    · exact hv
    · by_cases H0 : v=[]
      · subst v
        change (l == j || sides[j]!.restrictTo == some l) = true at hv
        simp only [Bool.or_eq_true,beq_iff_eq] at hv
        rcases hv with heq|hv
        · subst l
          change (j == k || sides[k]!.restrictTo == some j) = true
          simp [hu]
        · have H := (restriction_subset hk hu).2.1
          rw [H] at hv
          contradiction
      · cases Hv : walk j v with
        | none => simp [Hv] at hv
        | some p =>
          have Hp := restriction_walk hk hu H0 Hv
          rw [Hp]
          simpa only [Hv] using hv

theorem legal_no_ban_subword {i j : Nat} {w b : List Nat} (hi : i < 42)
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
      have hno := List.all_eq_true.mp (List.all_eq_true.mp HazelChart.checked_language j (List.mem_range.mpr (state_size hj))) b hb
      have hn : walk j b = none := by cases h : walk j b <;> simp_all
      simp [hu,walk_append,hn] at H

/-- A root can be read from any legal initial state; the two initial
states need not coincide, and canonical pair swaps carry the witnesses. -/
def AnyLegal (w : List Nat) (j : Nat) : Prop :=
  ∃ i < 42, legal i w j = true

theorem anyLegal_append {u v : List Nat} {j l : Nat} (hu : AnyLegal u j)
    (hv : legal j v l = true) : AnyLegal (u++v) l := by
  obtain ⟨i,hi,hu⟩ := hu
  exact ⟨i,hi,legal_append hi hu hv⟩

theorem anyLegal_no_ban {w b : List Nat} {j : Nat} (hw : AnyLegal w j) (hb : b ∈ bans) :
    ¬ b <:+: w := by
  obtain ⟨i,hi,hw⟩ := hw
  exact legal_no_ban_subword hi hw hb

theorem accumulated_legal_from {rows : Array (List (Nat × Nat))} {seq : Nat → Node} {w : Nat → PairWords}
    (h0 : AnyLegal (w 0).left (canonicalRow rows (seq 0).id).i ∧
      AnyLegal (w 0).right (canonicalRow rows (seq 0).id).j)
    (hp : ∀ n, PairRel rows (seq n) (seq (n+1)) (w n) (w (n+1))) :
    ∀ n, AnyLegal (w n).left (canonicalRow rows (seq n).id).i ∧
      AnyLegal (w n).right (canonicalRow rows (seq n).id).j := by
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
    have hLL := anyLegal_append ih.1 hL
    have hRR := anyLegal_append ih.2 hR
    rw [hI,hJ,hv]
    by_cases hk : k<0
    · exact ⟨by simpa [hk] using hLL,by simpa [hk] using hRR⟩
    · exact ⟨by simpa [hk] using hRR,by simpa [hk] using hLL⟩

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


#print axioms accumulated_legal_from
#print axioms GrowingWord.no_banned_stream
#print axioms legal_append
#print axioms legal_no_ban_subword
end Berstein.AdaptiveHazelTraceCheck
