import B19Guard
import FlexibleFamilyPerron
import SuffixTransport

namespace Berstein.B19Guard
open Berstein.OutwardGuard Berstein.GuardCases Berstein.GuardTree Berstein.Pad20 Berstein.SuffixTransport
open HallRay.ContinuedFraction Berstein.FlexibleFamily
set_option maxHeartbeats 0
set_option maxRecDepth 8000

/-- Use plain padding unless a ban ending in 2 would close at this boundary. -/
def choosePad (w : List Nat) : Nat :=
  if hasBan profile (w ++ (2 :: sep64)) then 1 else 2

def padsOK : Bool :=
  (suffixStates profile).all (fun s =>
    !hasBan profile (s ++ (2 :: sep64)) ||
    !hasBan profile (s ++ (1 :: sep64)))

theorem pads_ok : padsOK = true := by decide +kernel
theorem noEmpty : ∀ b ∈ profile.bans, b ≠ [] := by
  have h : profile.bans.all (fun b => decide (b ≠ [])) = true := by decide +kernel
  exact fun b hb => of_decide_eq_true (List.all_eq_true.mp h b hb)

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

theorem pad_valid (w : List Nat) (hw : Avoids profile w) :
    Avoids profile (w ++ (choosePad w :: sep64)) := by
  let ss := (suffixStates profile).filter (fun a => a.isSuffixOf w)
  have nil_legal : ([] : List Nat) ∈ suffixStates profile := by decide +kernel
  have nz : [] ∈ ss := by simp [ss,nil_legal]
  obtain ⟨c,hc,hm⟩ := longest ss (by intro he; simp [he] at nz)
  have hs := List.mem_filter.mp hc
  have hcw := List.isSuffixOf_iff_suffix.mp hs.2
  have hcpl (a : List Nat) (ha : a ∈ suffixStates profile) (haw : a <:+ w) :
      a <:+ c :=
    List.suffix_of_suffix_length_le haw hcw
      (hm a (List.mem_filter.mpr ⟨ha,List.isSuffixOf_iff_suffix.mpr haw⟩))
  have cover := List.all_eq_true.mp pads_ok c hs.1
  unfold choosePad
  split
  · rename_i h
    have one : (!hasBan profile (c ++ (1 :: sep64))) = true := by
      rcases Bool.or_eq_true_iff.mp cover with z | z
      · have legal₂ := (noBan_iff _ _).mp (by simpa using z)
        have h₂ := legal_extend profile c w (2 :: sep64) ⟨hcw,hcpl⟩ hw legal₂ noEmpty
        have H := (noBan_iff _ _).mpr h₂
        simp [h] at H
      · exact z
    exact legal_extend profile c w _ ⟨hcw,hcpl⟩ hw
      ((noBan_iff _ _).mp (by simpa using one)) noEmpty
  · rename_i h
    apply (noBan_iff _ _).mp
    simpa using h

theorem ready :
    Berstein.FlexibleFamily.Ready profile (4373473241263/1000000000000 : ℝ) choosePad := by
  refine ⟨noEmpty,?_,?_,by decide,by decide,by norm_num,?_,pad_valid,all_other_positions⟩
  · have h : profile.bans.all (fun b => b.any (fun d => d != 2)) = true := by decide +kernel
    exact fun b hb => List.all_eq_true.mp h b hb
  · have h : profile.bans.all (fun b => decide (b.length ≤ sep64.length)) = true := by decide +kernel
    exact fun b hb => of_decide_eq_true (List.all_eq_true.mp h b hb)
  · intro w
    unfold choosePad
    split <;> decide

#print axioms pad_valid
#print axioms ready
end Berstein.B19Guard
