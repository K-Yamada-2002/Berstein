import FiniteGuardTree

namespace Berstein.Pad20
open Berstein.GuardCases

/-- Return all legal proper prefixes of the forbidden words, including []. -/
def suffixStates (p : Profile) : List (List Nat) :=
  ((p.bans.flatMap fun b ↦ (List.range b.length).map (fun i ↦ b.take i)).eraseDups).filter
    (fun s ↦ !(hasBan p s))

def pad (long : Bool) (s : List Nat) : Nat :=
  if [2,1,3,1].isSuffixOf s || (long && [2,1,2,1,3,1,1,1,3,1,2,1].isSuffixOf s)
  then 1 else 2

def sep : List Nat := List.replicate 13 2

def checkPad (p : Profile) (long : Bool) : Bool :=
  (suffixStates p).all fun s ↦ !(hasBan p (s ++ (pad long s :: sep)))

theorem legal_row (p : Profile) (long : Bool) (h : checkPad p long = true)
    (s : List Nat) (hs : s ∈ suffixStates p) : Avoids p (s ++ (pad long s :: sep)) := by
  have h' := List.all_eq_true.mp h s hs
  have hf : hasBan p (s ++ (pad long s :: sep)) = false := by simpa using h'
  exact (noBan_iff _ _).1 hf

theorem r7_states_count : (suffixStates r7).length = 29 := by decide +kernel
theorem w13_states_count : (suffixStates w13).length = 38 := by decide +kernel
theorem r7_pads : checkPad r7 false = true := by decide +kernel
theorem w13_pads : checkPad w13 true = true := by decide +kernel
theorem w13_mutation :
    hasBan w13 ([2,1,2,1,3,1,1,1,3,1,2,1] ++ (2 :: sep)) = true := by decide +kernel

#print axioms legal_row
#print axioms r7_pads
#print axioms w13_pads
#print axioms w13_mutation

theorem avoids_iff_infix (p : Profile) (w : List Nat)
    (nonempty : ∀ b ∈ p.bans, b ≠ []) :
    Avoids p w ↔ ∀ b ∈ p.bans, ¬ (b <:+: w) := by
  constructor
  · intro ha b hb hi
    obtain ⟨x,y,h⟩ := hi
    have hpos : 0 < b.length := List.length_pos_iff.mpr (nonempty b hb)
    have hlt : x.length < w.length := by rw [← h]; simp only [List.length_append]; omega
    apply ha x.length hlt b hb
    rw [← h, List.drop_append]
    simp
  · intro ha i hi b hb he
    have h : ((w.drop i).take b.length) <:+: w :=
      (List.take_prefix b.length (w.drop i)).isInfix.trans (List.drop_suffix i w).isInfix
    exact ha b hb (he ▸ h)

theorem suffixState_of_split (p : Profile) (w a b : List Nat)
    (hb : a ++ b ∈ p.bans) (hne : b ≠ []) (ha : a <:+ w)
    (hw : ∀ z ∈ p.bans, ¬ (z <:+: w))
    (ne : ∀ z ∈ p.bans, z ≠ []) : a ∈ suffixStates p := by
  have hpos : 0 < b.length := List.length_pos_iff.mpr hne
  have hr : a.length < (a ++ b).length := by simp [hpos]
  have hmem : a ∈ p.bans.flatMap (fun x ↦ (List.range x.length).map (fun i ↦ x.take i)) := by
    apply List.mem_flatMap.mpr
    refine ⟨a ++ b, hb, List.mem_map.mpr ⟨a.length, List.mem_range.mpr hr, ?_⟩⟩
    simp
  have hva : Avoids p a := (avoids_iff_infix p a ne).2
    (fun z hz hza ↦ hw z hz (hza.trans ha.isInfix))
  unfold suffixStates
  apply List.mem_filter.mpr
  exact ⟨List.mem_eraseDups.mpr hmem, by simp [(noBan_iff p a).2 hva]⟩

/-- If c is a longest suffix state of w, the checked row for c controls
every ban that could cross from w into its initial pad and separator. -/
theorem one_side_of_longest (p : Profile) (long : Bool) (w c : List Nat)
    (hcheck : checkPad p long = true) (hw : Avoids p w)
    (hcs : c ∈ suffixStates p) (padEq : pad long w = pad long c)
    (hc : ∀ a ∈ suffixStates p, a <:+ w → a <:+ c)
    (ne : ∀ z ∈ p.bans, z ≠ []) :
    Avoids p (w ++ (pad long w :: sep)) := by
  have hw' := (avoids_iff_infix p w ne).1 hw
  have hc' := (avoids_iff_infix p (c ++ (pad long c :: sep)) ne).1
    (legal_row p long hcheck c hcs)
  apply (avoids_iff_infix p _ ne).2
  intro z hz hf
  rcases List.infix_append_iff_ne_nil.mp hf with hf | hf | ⟨a,b,_,hb,he,ha,hr⟩
  · exact hw' z hz hf
  · apply hc' z hz
    rw [← padEq]
    exact List.infix_append_of_infix_right hf
  · have hmem := suffixState_of_split p w a b (he ▸ hz) hb ha hw' ne
    have hpre : b <+: pad long c :: sep := by simpa only [← padEq] using hr
    exact hc' z hz (List.infix_append_iff.mpr (Or.inr (Or.inr ⟨a,b,he,hc a hmem ha,hpre⟩)))

#print axioms one_side_of_longest
private theorem exists_max_length (xs : List (List Nat)) (ne : xs ≠ []) :
    ∃ c ∈ xs, ∀ a ∈ xs, a.length ≤ c.length := by
  induction xs with
  | nil => exact (ne rfl).elim
  | cons x xs ih =>
    by_cases h : xs = []
    · subst xs
      exact ⟨x, by simp, by simp⟩
    · obtain ⟨y,hy,hmax⟩ := ih h
      by_cases hxy : x.length ≤ y.length
      · refine ⟨y, by simp [hy], ?_⟩
        intro a ha
        rcases List.mem_cons.mp ha with rfl | ha
        · exact hxy
        · exact hmax a ha
      · refine ⟨x, by simp, ?_⟩
        intro a ha
        rcases List.mem_cons.mp ha with rfl | ha
        · exact le_rfl
        · exact (hmax a ha).trans (by omega)

theorem one_side (p : Profile) (long : Bool) (w : List Nat)
    (hcheck : checkPad p long = true) (hw : Avoids p w)
    (empty : [] ∈ suffixStates p) (short : [2,1,3,1] ∈ suffixStates p)
    (extra : long = true → [2,1,2,1,3,1,1,1,3,1,2,1] ∈ suffixStates p)
    (ne : ∀ z ∈ p.bans, z ≠ []) : Avoids p (w ++ (pad long w :: sep)) := by
  let cs := (suffixStates p).filter (fun a ↦ a.isSuffixOf w)
  have h₀ : [] ∈ cs := by simp [cs, empty]
  obtain ⟨c,hc,hm⟩ := exists_max_length cs (by intro hc; simp [hc] at h₀)
  have hcs : c ∈ suffixStates p := (List.mem_filter.mp hc).1
  have hcw : c <:+ w := List.isSuffixOf_iff_suffix.mp (List.mem_filter.mp hc).2
  have hlong : ∀ a ∈ suffixStates p, a <:+ w → a <:+ c := by
    intro a ha haw
    exact List.suffix_of_suffix_length_le haw hcw
      (hm a (List.mem_filter.mpr ⟨ha, List.isSuffixOf_iff_suffix.mpr haw⟩))
  have htest (a : List Nat) (ha : a ∈ suffixStates p) : a.isSuffixOf w = a.isSuffixOf c := by
    apply Bool.eq_iff_iff.2
    simp only [List.isSuffixOf_iff_suffix]
    exact ⟨hlong a ha, fun h ↦ h.trans hcw⟩
  have hpad : pad long w = pad long c := by
    cases hl : long
    · simp [pad, htest _ short]
    · simp [pad, htest _ short, htest _ (extra hl)]
  exact one_side_of_longest p long w c hcheck hw hcs hpad hlong ne

theorem r7_one_side (w : List Nat) (hw : Avoids r7 w) :
    Avoids r7 (w ++ (pad false w :: sep)) := by
  apply one_side r7 false w r7_pads hw (by decide +kernel) (by decide +kernel)
  · simp
  · simp [r7]

theorem w13_one_side (w : List Nat) (hw : Avoids w13 w) :
    Avoids w13 (w ++ (pad true w :: sep)) := by
  apply one_side w13 true w w13_pads hw (by decide +kernel) (by decide +kernel)
  · intro _
    decide +kernel
  · simp [w13]

#print axioms r7_one_side
#print axioms w13_one_side
theorem avoids_reverse (p : Profile) (w : List Nat)
    (closed : ∀ b ∈ p.bans, b.reverse ∈ p.bans)
    (ne : ∀ b ∈ p.bans, b ≠ []) (h : Avoids p w) :
    Avoids p w.reverse := by
  apply (avoids_iff_infix p w.reverse ne).2
  intro b hb hf
  exact (avoids_iff_infix p w ne).1 h b.reverse (closed b hb) (by simpa using hf.reverse)

theorem avoids_join (p : Profile) (x mid y : List Nat)
    (ne : ∀ b ∈ p.bans, b ≠ []) (short : ∀ b ∈ p.bans, b.length ≤ mid.length)
    (hl : Avoids p (x ++ mid)) (hr : Avoids p (mid ++ y)) :
    Avoids p ((x ++ mid) ++ y) := by
  apply (avoids_iff_infix p _ ne).2
  intro b hb hf
  have hR := (avoids_iff_infix p _ ne).1 hr b hb
  rcases List.infix_append_iff.mp hf with hf | hf | ⟨a,c,hab,ha,hc⟩
  · exact (avoids_iff_infix p _ ne).1 hl b hb hf
  · exact hR (List.infix_append_of_infix_right hf)
  · have hlen := short b hb
    rw [hab, List.length_append] at hlen
    have ham : a <:+ mid :=
      List.suffix_of_suffix_length_le ha (List.suffix_append x mid) (by omega)
    exact hR (List.infix_append_iff.mpr (Or.inr (Or.inr ⟨_,_,hab,ham,hc⟩)))

def seam (long : Bool) (l r : List Nat) : List Nat :=
  ((l ++ [pad long l]) ++ sep) ++ ([pad long r] ++ r.reverse)

private theorem sep_reverse : sep.reverse = sep := by decide +kernel

theorem seam_of_one_side (p : Profile) (long : Bool) (l r : List Nat)
    (ne : ∀ b ∈ p.bans, b ≠ []) (short : ∀ b ∈ p.bans, b.length ≤ sep.length)
    (closed : ∀ b ∈ p.bans, b.reverse ∈ p.bans)
    (hl : Avoids p (l ++ (pad long l :: sep)))
    (hr : Avoids p (r ++ (pad long r :: sep))) :
    Avoids p (seam long l r) := by
  have hrev := avoids_reverse p _ closed ne hr
  apply avoids_join p _ _ _ ne short
  · simpa [List.append_assoc] using hl
  · simpa [List.reverse_append, sep_reverse, List.append_assoc] using hrev

theorem r7_seam (l r : List Nat) (hl : Avoids r7 l) (hr : Avoids r7 r) :
    Avoids r7 (seam false l r) := by
  apply seam_of_one_side r7 false l r
  · simp [r7]
  · simp [r7, sep]
  · intro b hb
    simp [r7] at hb
    rcases hb with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel
  · exact r7_one_side l hl
  · exact r7_one_side r hr

theorem w13_seam (l r : List Nat) (hl : Avoids w13 l) (hr : Avoids w13 r) :
    Avoids w13 (seam true l r) := by
  apply seam_of_one_side w13 true l r
  · simp [w13]
  · simp [w13, sep]
  · intro b hb
    simp [w13] at hb
    rcases hb with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel
  · exact w13_one_side l hl
  · exact w13_one_side r hr

#print axioms r7_seam
#print axioms w13_seam
end Berstein.Pad20
