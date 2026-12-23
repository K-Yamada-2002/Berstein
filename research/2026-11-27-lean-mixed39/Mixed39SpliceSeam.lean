import Mixed39SplicePad

namespace Berstein.Mixed39.Splice
open Guard

def cut (a : List Nat) := a.drop (a.length - 4)

theorem ban_infix_of_false {a b : List Nat} (ha : hasBan a = false)
    (hb : b ∈ banned) : ¬ b <:+: a := by
  intro h
  have he : hasBan a = true :=
    List.any_eq_true.mpr ⟨b, hb, List.isInfixOf_internal_iff_isInfix.mpr h⟩
  simp_all

theorem hasBan_false_of_no_infix {a : List Nat}
    (h : ∀ b ∈ banned, ¬ b <:+: a) : hasBan a = false := by
  cases he : hasBan a
  · rfl
  · obtain ⟨b,hb,hi⟩ := List.any_eq_true.mp he
    exact (h b hb (List.isInfixOf_internal_iff_isInfix.mp hi)).elim

theorem ban_reverse_mem {b : List Nat} (hb : b ∈ banned) :
    b.reverse ∈ banned := by
  simp [banned] at hb ⊢
  rcases hb with rfl | rfl | rfl <;> decide

theorem ban_len {b : List Nat} (hb : b ∈ banned) : b.length ≤ 5 := by
  simp [banned] at hb
  rcases hb with rfl | rfl | rfl <;> decide

theorem hasBan_reverse_false {a : List Nat} (ha : hasBan a = false) :
    hasBan a.reverse = false := by
  apply hasBan_false_of_no_infix
  intro b hb hi
  exact ban_infix_of_false ha (ban_reverse_mem hb) (by simpa using hi.reverse)

theorem mem_words {a : List Nat} (h : ∀ x ∈ a, x ∈ [1,2,3]) :
    a ∈ words a.length := by
  induction a with
  | nil => simp [words]
  | cons d a ih =>
    simp only [List.length_cons, words, List.mem_flatMap]
    refine ⟨d, h _ (by simp), List.mem_map.mpr ⟨a, ih ?_, rfl⟩⟩
    intro x hx
    exact h _ (by simp [hx])

theorem cut_suffix (a : List Nat) : cut a <:+ a := List.drop_suffix _ _

theorem cut_length (a : List Nat) : (cut a).length ≤ 4 := by simp [cut]; omega

theorem cut_in_contexts {a : List Nat} (ht : ∀ x ∈ a, x ∈ [1,2,3])
    (ha : hasBan a = false) : cut a ∈ cutContexts := by
  apply List.mem_filter.mpr
  refine ⟨List.mem_flatMap.mpr ⟨_,List.mem_range.mpr (by have := cut_length a; omega), mem_words ?_⟩,?_⟩
  · intro x hx
    exact ht x ((cut_suffix a).sublist.subset hx)
  · cases h : hasBan (cut a)
    · rfl
    · rw [hasBan_mono (cut_suffix a).isInfix h] at ha
      contradiction

theorem short_suffix_cut {s a : List Nat} (h : s <:+ a) (h4 : s.length ≤ 4) :
    s <:+ cut a := by
  apply List.suffix_iff_eq_drop.mpr
  have hle := h.length_le
  have hS := List.suffix_iff_eq_drop.mp h
  rw [hS]
  simp only [cut, List.length_drop, List.drop_drop]
  -- The two drops remove exactly the prefix before the given suffix.
  congr 1
  omega

theorem pad_cut (a : List Nat) : pad (cut a) = pad a := by
  have h : [2,1,3,1] <:+ cut a ↔ [2,1,3,1] <:+ a :=
    ⟨fun h => h.trans (cut_suffix _), fun h => short_suffix_cut h (by decide)⟩
  simp only [pad, List.isSuffixOf_iff_suffix]
  by_cases he : [2,1,3,1] <:+ a
  · have h' := h.mpr he
    simp [he, h']
  · have h' : ¬ [2,1,3,1] <:+ cut a := fun hp => he (h.mp hp)
    simp [he, h']

def bridge (a b : List Nat) := [pad a] ++ separator ++ [pad b]

theorem bridge_len (a b : List Nat) : (bridge a b).length = 7 := by
  simp [bridge, separator]

theorem seam_eq (a b : List Nat) : seam a b = a ++ (bridge a b ++ b.reverse) := by
  simp [seam,bridge,List.append_assoc]

theorem short_prefix_in_bridge {q a b : List Nat}
    (hp : q <+: bridge a b ++ b.reverse) (hq : q.length ≤ 4) :
    q <+: bridge a b := by
  apply List.prefix_iff_eq_take.mpr
  have he := List.prefix_iff_eq_take.mp hp
  rw [List.take_append_of_le_length (by rw [bridge_len]; omega)] at he
  exact he

/-- The exact finite check for four digits at each cut implies legality
of the entire unmarked segment between two centers, of arbitrary radii. -/
theorem arbitrary_seam_legal {a b : List Nat}
    (ht : ∀ x ∈ a, x ∈ [1,2,3]) (hs : ∀ x ∈ b, x ∈ [1,2,3])
    (ha : hasBan a = false) (hb : hasBan b = false) :
    hasBan (seam a b) = false := by
  have hcut := seam_context_legal (cut_in_contexts ht ha) (cut_in_contexts hs hb)
  rw [seam_eq, show bridge (cut a) (cut b) = bridge a b by simp [bridge, pad_cut]] at hcut
  apply hasBan_false_of_no_infix
  intro ban hban hOcc
  have hlen := ban_len hban
  rw [seam_eq, List.infix_append_iff_ne_nil] at hOcc
  rcases hOcc with h | h | ⟨p,q,hp,hq,he,hpa,hqb⟩
  · exact ban_infix_of_false ha hban h
  · rw [List.infix_append_iff_ne_nil] at h
    rcases h with h | h | ⟨p,q,hp,hq,he, hpa,hqb⟩
    · exact ban_infix_of_false hcut hban
        (h.trans (List.infix_append_left.trans List.infix_append_right))
    · exact ban_infix_of_false (hasBan_reverse_false hb) hban h
    · have hp0 := List.length_pos_of_ne_nil hp
      have hq4 : q.length ≤ 4 := by rw [he,List.length_append] at hlen; omega
      have hq' : q <+: (cut b).reverse := by
        rw [← List.reverse_reverse q] at hqb
        have hh := (List.reverse_prefix.mp hqb)
        simpa using (short_suffix_cut hh (by simpa using hq4)).reverse
      exact ban_infix_of_false hcut hban
        ((List.infix_append_iff.mpr (Or.inr (Or.inr ⟨p,q,he,hpa,hq'⟩))).trans
          List.infix_append_right)
  · have hq0 := List.length_pos_of_ne_nil hq
    have hp0 := List.length_pos_of_ne_nil hp
    have hp4 : p.length ≤ 4 := by rw [he,List.length_append] at hlen; omega
    have hq4 : q.length ≤ 4 := by rw [he,List.length_append] at hlen; omega
    have hq' : q <+: bridge a b ++ (cut b).reverse :=
      (short_prefix_in_bridge hqb hq4).trans (List.prefix_append _ _)
    exact ban_infix_of_false hcut hban
      (List.infix_append_iff.mpr (Or.inr (Or.inr ⟨p,q,he,short_suffix_cut hpa hp4,hq'⟩)))

#print axioms arbitrary_seam_legal
end Berstein.Mixed39.Splice
