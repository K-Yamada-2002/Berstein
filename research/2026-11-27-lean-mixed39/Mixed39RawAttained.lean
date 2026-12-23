import Mixed39RawContexts

namespace Berstein.Mixed39.Raw
open HallRay.ContinuedFraction Guard
open Berstein.Mixed39.Cell4 (pq)
open Berstein.Mixed39.Splice (ban_infix_of_false hasBan_false_of_no_infix)

theorem attach_shift (w : List Nat) (p : Array Nat) :
    (fun k => attach w p (w.length+k)) = attach [] p := by
  funext k
  have hk : ¬ w.length+k < w.length := by omega
  have he : w.length+k-w.length = k := by omega
  simp [attach,hk,he]

theorem prefix_attach (w : List Nat) (p : Array Nat) (n : Nat)
    (hw : ∀ d ∈ w, 1 ≤ d) :
    natPrefix (attach w p) (w.length+n) = w ++ periodicPrefix p n := by
  rw [natPrefix_split, attach_shift, periodicPrefix]
  have he : natPrefix (attach w p) w.length = w := by
    change (List.range w.length).map (Subtype.val ∘ attach w p) = w
    rw [← List.map_map, range_attach_prefix]
    simp only [asWord,List.map_map,Function.comp_def,pq]
    exact (List.map_congr_left (g := id) (fun d hd => max_eq_left (hw d hd))).trans (List.map_id w)
  rw [he]

theorem all_prefixes_of_long {u : Nat → PartialQuotient} {n : Nat}
    (h : ∀ k, hasBan (natPrefix u (n+k)) = false) :
    ∀ k, hasBan (natPrefix u k) = false := by
  intro k
  by_cases hk : k ≤ n
  · have hh := h 0
    simp only [Nat.add_zero] at hh
    apply hasBan_false_of_no_infix
    intro b hb hi
    have he : natPrefix u k <+: natPrefix u n := by
      obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le hk
      rw [natPrefix_split]
      exact List.prefix_append _ _
    exact ban_infix_of_false hh hb (hi.trans he.isInfix)
  · obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le (by omega : n ≤ k)
    exact h j

def ternary (w : List Nat) : Prop := ∀ d ∈ w, d ∈ [1,2,3]

def ternaryCheck (w : List Nat) : Bool := w.all (fun d => decide (d ∈ ([1,2,3] : List Nat)))

theorem ternary_sound {w : List Nat} (h : ternaryCheck w = true) : ternary w := by
  intro d hd
  exact of_decide_eq_true (List.all_eq_true.mp h d hd)

theorem grafts_ternary (i : Fin 49) :
    let g := Shape.grafts[i.val]?.getD ⟨0,[],0,[]⟩
    ternary g.left ∧ ternary g.right := by
  have h : ∀ j : Fin 49, let g := Shape.grafts[j.val]?.getD ⟨0,[],0,[]⟩
    ternaryCheck g.left = true ∧ ternaryCheck g.right = true := by decide +kernel
  exact ⟨ternary_sound (h i).1,ternary_sound (h i).2⟩

theorem ternary_path {i j : Nat} {u : List Nat} (hp : Shape.Path i u j)
    {w : List Nat} (hw : ternary w) : ternary (w++u) := by
  induction hp generalizing w with
  | nil => simpa using hw
  | cons k _ ih =>
    have h : ∀ e : Fin 70, (Shape.edge e).digit ∈ ([1,2,3] : List Nat) := by decide +kernel
    have hnext : ternary (w++[(Shape.edge k).digit]) := by
      intro d hd
      simp only [List.mem_append, List.mem_singleton] at hd
      rcases hd with hd | rfl
      · exact hw d hd
      · exact h k
    simpa [List.append_assoc] using ih hnext

theorem attach_le (w : List Nat) (p : Array Nat)
    (hw : ternary w) (hp : ternary p.toList) (n : Nat) :
    (attach w p n).val ≤ 3 := by
  unfold attach
  split
  · rename_i hn
    rw [List.getElem?_eq_getElem hn]
    have hd := hw w[n] (List.getElem_mem hn)
    simp only [pq,Nat.max_le,Option.getD_some]
    simp at hd
    omega
  · cases he : p[(n-w.length)%8]? with
    | none => decide
    | some d =>
      have hd := hp d (Array.mem_def.mp (Array.mem_of_getElem? he))
      simp only [pq,Nat.max_le,Option.getD_some]
      simp at hd
      omega

/-- The two graph endpoints are attained with the actual prefix and actual
period tails. No assumption that these attained endpoints are extrema. -/
theorem both_attained (i : Fin 26) {w : List Nat}
    (hw : consistent i.val w) (ht : ternary w) :
    (∃ u : Nat → PartialQuotient,
      (∀ k, (u k).val ≤ 3) ∧
      (∀ k, hasBan (natPrefix u k) = false) ∧
      natPrefix u w.length = w ∧
      value 0 u = tailMap (asWord w) (value 0 (attach [] (state i.val).leftPeriod))) ∧
    (∃ u : Nat → PartialQuotient,
      (∀ k, (u k).val ≤ 3) ∧
      (∀ k, hasBan (natPrefix u k) = false) ∧
      natPrefix u w.length = w ∧
      value 0 u = tailMap (asWord w) (value 0 (attach [] (state i.val).rightPeriod))) := by
  have hpos : ∀ d ∈ w, 1 ≤ d := by
    intro d hd
    have hm := ht d hd
    simp at hm
    omega
  have hper : ∀ j : Fin 26,
      ternaryCheck (state j.val).leftPeriod.toList = true ∧
      ternaryCheck (state j.val).rightPeriod.toList = true := by decide +kernel
  constructor
  · refine ⟨attach w (state i.val).leftPeriod, attach_le _ _ ht (ternary_sound (hper i).1), ?_, ?_, value_attach _ _⟩
    · apply all_prefixes_of_long (n := w.length)
      intro k
      rw [prefix_attach _ _ _ hpos]
      exact (continuation_legal i hw k).1
    · simpa [periodicPrefix,natPrefix] using prefix_attach w (state i.val).leftPeriod 0 hpos
  · refine ⟨attach w (state i.val).rightPeriod, attach_le _ _ ht (ternary_sound (hper i).2), ?_, ?_, value_attach _ _⟩
    · apply all_prefixes_of_long (n := w.length)
      intro k
      rw [prefix_attach _ _ _ hpos]
      exact (continuation_legal i hw k).2
    · simpa [periodicPrefix,natPrefix] using prefix_attach w (state i.val).rightPeriod 0 hpos

#print axioms both_attained
end Berstein.Mixed39.Raw
