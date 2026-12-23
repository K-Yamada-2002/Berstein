import OutwardRooted
import SuffixTransport

/-! A checked one-digit pad and a 64-twos separator keep each finite
guard window inside one permitted direction, without symmetrizing the
language. The extra pad digit 2 on a no-pad row merely lengthens the
all-2 segment of the published construction. -/
namespace Berstein.OutwardGuard
open Berstein.GuardCases Berstein.GuardTree Berstein.Pad20 Berstein.SuffixTransport

def outwardPad (s : List Nat) : Nat :=
  if [2,1,3,1].isSuffixOf s || [3,1,2,1,3,1].isSuffixOf s then 1 else 2

def sep64 : List Nat := List.replicate 64 2

def checkAllPads : Bool :=
  (suffixStates profile).all (fun s => !hasBan profile (s ++ (outwardPad s :: sep64)))

theorem check_all_pads : checkAllPads = true := by decide +kernel

theorem pad_states : (suffixStates profile).length = 39 := by decide +kernel

theorem no_pad_rejected :
    hasBan profile ([3,1,2,1,3,1] ++ (2 :: sep64)) = true := by decide +kernel

private theorem longest (ss : List (List Nat)) (ne : ss ≠ []) :
    ∃ c ∈ ss, ∀ a ∈ ss, a.length ≤ c.length := by
  induction ss with
  | nil => exact (ne rfl).elim
  | cons x xs ih =>
      by_cases h : xs = []
      · subst xs
        exact ⟨x,by simp,by simp⟩
      · obtain ⟨c,hc,hm⟩ := ih h
        by_cases hx : x.length ≤ c.length
        · exact ⟨c, by simp [hc], by simpa using ⟨hx,hm⟩⟩
        · refine ⟨x, by simp, ?_⟩
          intro a ha
          rcases List.mem_cons.mp ha with rfl | ha
          · exact le_rfl
          · exact (hm a ha).trans (by omega)

theorem outward_one_side (w : List Nat) (hw : Avoids profile w) :
    Avoids profile (w ++ (outwardPad w :: sep64)) := by
  let ss := (suffixStates profile).filter (fun a => a.isSuffixOf w)
  have nil_legal : ([] : List Nat) ∈ suffixStates profile := by decide +kernel
  have h₀ : [] ∈ ss := by simp [ss,nil_legal]
  obtain ⟨c,hc,hm⟩ := longest ss (by intro he; simp [he] at h₀)
  have hs := List.mem_filter.mp hc
  have hcw := List.isSuffixOf_iff_suffix.mp hs.2
  have complete (a : List Nat) (ha : a ∈ suffixStates profile) (haw : a <:+ w) :
      a <:+ c :=
    List.suffix_of_suffix_length_le haw hcw
      (hm a (List.mem_filter.mpr ⟨ha,List.isSuffixOf_iff_suffix.mpr haw⟩))
  have same (a : List Nat) (ha : a ∈ suffixStates profile) :
      a.isSuffixOf w = a.isSuffixOf c := by
    apply Bool.eq_iff_iff.2
    simp only [List.isSuffixOf_iff_suffix]
    exact ⟨complete a ha, fun h => h.trans hcw⟩
  have short : [2,1,3,1] ∈ suffixStates profile := by decide +kernel
  have extra : [3,1,2,1,3,1] ∈ suffixStates profile := by decide +kernel
  have e : outwardPad w = outwardPad c := by
    simp [outwardPad,same _ short,same _ extra]
  have legal : Avoids profile (c ++ (outwardPad c :: sep64)) := by
    exact (noBan_iff _ _).mp
      (by simpa using List.all_eq_true.mp check_all_pads c hs.1)
  apply legal_extend profile c w _ ⟨hcw,complete⟩ hw
  · rw [e]
    exact legal
  · simp [profile]

/-- An infix no longer than the separator cannot see non-separator
digits in both longer words. -/
theorem short_infix_of_separated {α : Type} (l mid r w : List α)
    (hLen : w.length ≤ mid.length) (hw : w <:+: (l ++ mid) ++ r) :
    w <:+: l ++ mid ∨ w <:+: mid ++ r := by
  rcases List.infix_append_iff.mp hw with h | h | ⟨a,b,eq,ha,hb⟩
  · exact Or.inl h
  · exact Or.inr (List.infix_append_of_infix_right h)
  · have hbnd : a.length ≤ mid.length := by
      rw [eq,List.length_append] at hLen
      omega
    refine Or.inr (List.infix_append_iff.mpr (Or.inr (Or.inr ⟨a,b,eq,?_,hb⟩)))
    exact List.suffix_of_suffix_length_le ha (List.suffix_append _ _) hbnd

def mixedSeam (l r : List Nat) : List Nat :=
  ((l ++ [outwardPad l]) ++ sep64) ++ (outwardPad r :: r.reverse)

theorem mixed_window (l r w : List Nat) (hl : Avoids profile l) (hr : Avoids profile r)
    (hLen : w.length ≤ 41) (hw : w <:+: mixedSeam l r) :
    Avoids profile w ∨ Avoids (reversed profile) w := by
  have ne : ∀ b ∈ profile.bans, b ≠ [] := by simp [profile]
  have len : w.length ≤ sep64.length := by simp [sep64]; omega
  rcases short_infix_of_separated _ _ _ _ len hw with h|h
  · left
    apply (avoids_iff_infix _ _ ne).2
    intro b hb hf
    have hl' := outward_one_side l hl
    simp only [List.append_assoc,List.singleton_append] at h
    exact (avoids_iff_infix _ _ ne).1 hl' b hb (hf.trans h)
  · right
    apply (avoids_iff_infix _ _ (reverse_ne _ ne)).2
    intro b hb hf
    have hr' := avoids_reverse_direction _ _ ne (outward_one_side r hr)
    have hrev : (r ++ (outwardPad r :: sep64)).reverse =
        sep64 ++ (outwardPad r :: r.reverse) := by
      simp [List.reverse_append,List.reverse_cons,sep64]
    rw [hrev] at hr'
    exact (avoids_iff_infix _ _ (reverse_ne _ ne)).1 hr' b hb (hf.trans h)

#print axioms pad_states
#print axioms check_all_pads
#print axioms no_pad_rejected
#print axioms outward_one_side
#print axioms mixed_window
end Berstein.OutwardGuard
