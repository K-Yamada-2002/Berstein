import GuardPad20

namespace Berstein.SuffixTransport
open Berstein.GuardCases Berstein.Pad20

structure Summary (p : Profile) (c w : List Nat) : Prop where
  suffix : c <:+ w
  complete : ∀ a ∈ suffixStates p, a <:+ w → a <:+ c

def checkSummary (p : Profile) (c w : List Nat) : Bool :=
  c.isSuffixOf w && (suffixStates p).all (fun a => !a.isSuffixOf w || a.isSuffixOf c)

theorem checkSummary_sound (p : Profile) (c w : List Nat)
    (h : checkSummary p c w = true) : Summary p c w := by
  obtain ⟨hc,hw⟩ := Bool.and_eq_true_iff.mp h
  refine ⟨List.isSuffixOf_iff_suffix.mp hc,?_⟩
  intro a ha hs
  have ht := List.all_eq_true.mp hw a ha
  simpa [List.isSuffixOf_iff_suffix.mpr hs,List.isSuffixOf_iff_suffix] using ht

theorem suffix_append_general {α : Type} {x y s : List α}
    (h : s <:+ x ++ y) :
    s <:+ y ∨ ∃ a, s = a ++ y ∧ a <:+ x := by
  by_cases hk : s.length ≤ y.length
  · exact Or.inl (List.suffix_of_suffix_length_le h (List.suffix_append _ _) hk)
  · have hy : y <:+ s := List.suffix_of_suffix_length_le (List.suffix_append _ _) h (by omega)
    obtain ⟨a,ha⟩ := hy
    obtain ⟨b,hb⟩ := h
    rw [← ha,← List.append_assoc] at hb
    have eq : b ++ a = x := List.append_cancel_right hb
    exact Or.inr ⟨a,ha.symm,⟨b,eq⟩⟩

theorem suffix_append_both {α : Type} {a x y : List α} (h : a <:+ x) :
    a ++ y <:+ x ++ y := by
  obtain ⟨c,hc⟩ := h
  exact ⟨c,by rw [← List.append_assoc,hc]⟩

theorem prefix_in_states (p : Profile) {a c : List Nat} (ha : a <+: c)
    (hc : c ∈ suffixStates p) (ne : ∀ b ∈ p.bans, b ≠ []) :
    a ∈ suffixStates p := by
  unfold suffixStates at hc
  rcases List.mem_filter.mp hc with ⟨hc,ok⟩
  obtain ⟨b,hb,hc⟩ := List.mem_flatMap.mp (List.mem_eraseDups.mp hc)
  obtain ⟨idx,hidx,hc⟩ := List.mem_map.mp hc
  have hi := List.mem_range.mp hidx
  have hl : a.length < b.length := by
    have H := ha.length_le
    rw [← hc,List.length_take,min_eq_left hi.le] at H
    omega
  have ht : a = b.take a.length := by
    apply List.prefix_iff_eq_take.mp
    exact ha.trans (hc ▸ List.take_prefix idx b)
  have hca : Avoids p a := (avoids_iff_infix p a ne).2
    (fun z hz hf => (avoids_iff_infix p c ne).1
      ((noBan_iff _ _).mp (by simpa using ok)) z hz (hf.trans ha.isInfix))
  apply List.mem_filter.mpr
  exact ⟨List.mem_eraseDups.mpr (List.mem_flatMap.mpr ⟨b,hb,
    List.mem_map.mpr ⟨a.length,List.mem_range.mpr hl,ht.symm⟩⟩),
    by simp [(noBan_iff _ _).mpr hca]⟩

theorem update (p : Profile) (c d w e : List Nat) (hc : Summary p c w)
    (hd : Summary p d (c++e)) (ne : ∀ b ∈ p.bans, b ≠ []) : Summary p d (w++e) := by
  have h : c ++ e <:+ w ++ e := suffix_append_both hc.suffix
  refine ⟨hd.suffix.trans h,?_⟩
  intro a hstate hsa
  apply hd.complete a hstate
  rcases suffix_append_general hsa with he | ⟨q,eq,hq⟩
  · exact List.suffix_append_of_suffix he
  · have qstate : q ∈ suffixStates p := prefix_in_states p (eq ▸ List.prefix_append _ _) hstate ne
    rw [eq]
    exact suffix_append_both (hc.complete q qstate hq)

theorem legal_extend (p : Profile) (c w e : List Nat) (hc : Summary p c w)
    (hw : Avoids p w) (he : Avoids p (c++e)) (ne : ∀ b ∈ p.bans, b ≠ []) :
    Avoids p (w++e) := by
  apply (avoids_iff_infix p _ ne).2
  intro b hb h
  have hw' := (avoids_iff_infix p _ ne).1 hw
  have he' := (avoids_iff_infix p _ ne).1 he
  rcases List.infix_append_iff_ne_nil.mp h with h | h | ⟨a,z,_,hn,eq,ha,hz⟩
  · exact hw' b hb h
  · exact he' b hb (List.infix_append_of_infix_right h)
  · have hm := suffixState_of_split p w a z (eq ▸ hb) hn ha hw' ne
    exact he' b hb (List.infix_append_iff.mpr (Or.inr (Or.inr ⟨a,z,eq,hc.complete a hm ha,hz⟩)))

def checkStep (p : Profile) (c e d : List Nat) : Bool :=
  !hasBan p (c++e) && checkSummary p d (c++e)

theorem checkStep_sound (p : Profile) (c e d w : List Nat)
    (h : checkStep p c e d = true) (hw : Avoids p w) (hc : Summary p c w)
    (ne : ∀ b ∈ p.bans, b ≠ []) :
    Avoids p (w++e) ∧ Summary p d (w++e) := by
  obtain ⟨hlegal,hd⟩ := Bool.and_eq_true_iff.mp h
  exact ⟨legal_extend p c w e hc hw ((noBan_iff _ _).mp (by simpa using hlegal)) ne,
    update p c d w e hc (checkSummary_sound _ _ _ hd) ne⟩

#print axioms checkStep_sound
end Berstein.SuffixTransport
