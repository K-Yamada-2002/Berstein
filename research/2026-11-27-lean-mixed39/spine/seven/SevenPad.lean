import SevenProfile
import GuardedFamilyReceipt
import OutwardPad
import SuffixTransport

/-! A checked one-digit pad and a 64-twos separator keep each finite
guard window inside one permitted direction, without symmetrizing the
language. The extra pad digit 2 on a no-pad row merely lengthens the
all-2 segment of the published construction. -/
namespace Berstein.SevenGuard
open Berstein.OutwardGuard
open Berstein.GuardCases Berstein.GuardTree Berstein.Pad20 Berstein.SuffixTransport

def checkAllPads : Bool :=
  (suffixStates p0).all (fun s =>
    !hasBan p0 (s ++ (2 :: sep64)) &&
    (!(s.isEmpty || [1].isSuffixOf s) || !hasBan p0 (s ++ (1 :: sep64))))

theorem check_all_pads : checkAllPads = true := by decide +kernel

theorem pad_one_ends_one (w : List Nat) (h : outwardPad w = 1) : [1] <:+ w := by
  unfold outwardPad at h
  split at h
  · rename_i H
    rcases Bool.or_eq_true_iff.mp H with q | q
    · exact (show [1] <:+ [2,1,3,1] from by decide).trans (List.isSuffixOf_iff_suffix.mp q)
    · exact (show [1] <:+ [3,1,2,1,3,1] from by decide).trans (List.isSuffixOf_iff_suffix.mp q)
  · simp at h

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

theorem outward_one_side (w : List Nat) (hw : Avoids p0 w) :
    Avoids p0 (w ++ (outwardPad w :: sep64)) := by
  let ss := (suffixStates p0).filter (fun a => a.isSuffixOf w)
  have nil_legal : ([] : List Nat) ∈ suffixStates p0 := by decide +kernel
  have h₀ : [] ∈ ss := by simp [ss,nil_legal]
  obtain ⟨c,hc,hm⟩ := longest ss (by intro he; simp [he] at h₀)
  have hs := List.mem_filter.mp hc
  have hcw := List.isSuffixOf_iff_suffix.mp hs.2
  have complete (a : List Nat) (ha : a ∈ suffixStates p0) (haw : a <:+ w) :
      a <:+ c :=
    List.suffix_of_suffix_length_le haw hcw
      (hm a (List.mem_filter.mpr ⟨ha,List.isSuffixOf_iff_suffix.mpr haw⟩))
  have rule := Bool.and_eq_true_iff.mp (List.all_eq_true.mp check_all_pads c hs.1)
  have legal : Avoids p0 (c ++ (outwardPad w :: sep64)) := by
    have cases_pad : outwardPad w = 1 ∨ outwardPad w = 2 := by
      unfold outwardPad
      split <;> simp
    rcases cases_pad with h | h
    · have test : (c.isEmpty || [1].isSuffixOf c) = true := by
        by_cases emp : c = []
        · simp [emp]
        · have suf : [1] <:+ c :=
            List.suffix_of_suffix_length_le (pad_one_ends_one _ h) hcw (by
              have := List.length_pos_iff.mpr emp; simp; omega)
          simp [List.isSuffixOf_iff_suffix.mpr suf]
      rw [h]
      apply (noBan_iff _ _).1
      have H : (!(c.isEmpty || [1].isSuffixOf c) || !hasBan p0 (c ++ (1 :: sep64))) = true := rule.2
      rw [test] at H
      simpa using H
    · rw [h]
      exact (noBan_iff _ _).1 (by simpa using rule.1)
  apply legal_extend p0 c w _ ⟨hcw,complete⟩ hw legal
  simp [p0]


theorem bans_eq (low : Bool) (l r : List Nat) : (p low l r).bans = p0.bans := by
  cases low <;> rfl

theorem avoids_same (low : Bool) (l r w : List Nat) : Avoids (p low l r) w ↔ Avoids p0 w := by
  unfold Avoids
  rw [bans_eq]

theorem nonempty_bans (low : Bool) (l r : List Nat) : ∀ b ∈ (p low l r).bans, b ≠ [] := by
  rw [bans_eq]
  simp [p0]

theorem non_two_bans (low : Bool) (l r : List Nat) : ∀ b ∈ (p low l r).bans, b.any (fun d => d != 2) = true := by
  intro b h
  rw [bans_eq] at h
  simp [p0] at h
  rcases h with rfl | rfl <;> decide +kernel

theorem short_bans (low : Bool) (l r : List Nat) : ∀ b ∈ (p low l r).bans, b.length ≤ sep64.length := by
  rw [bans_eq]
  simp [p0,sep64]

theorem cap_gt_two (low : Bool) (l r : List Nat) : (2 : ℝ) < ((p low l r).cap : ℝ) := by
  cases low <;> norm_num [p,p0,p1]

theorem pad_legal (low : Bool) (l r w : List Nat) (hw : Avoids (p low l r) w) :
    Avoids (p low l r) (w ++ (outwardPad w :: sep64)) :=
  (avoids_same _ _ _ _).2 (outward_one_side w ((avoids_same _ _ _ _).1 hw))

#print axioms outward_one_side
end Berstein.SevenGuard
