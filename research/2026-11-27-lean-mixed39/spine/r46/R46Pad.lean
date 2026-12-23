import R46Guard
import OutwardPad
import SuffixTransport

/-! A checked one-digit pad and a 64-twos separator keep each finite
guard window inside one permitted direction, without symmetrizing the
language. The extra pad digit 2 on a no-pad row merely lengthens the
all-2 segment of the published construction. -/
namespace Berstein.R46Guard
open Berstein.OutwardGuard
open Berstein.GuardCases Berstein.GuardTree Berstein.Pad20 Berstein.SuffixTransport

def checkAllPads : Bool :=
  (suffixStates profile).all (fun s => !hasBan profile (s ++ (outwardPad s :: sep64)))

theorem check_all_pads : checkAllPads = true := by decide +kernel

theorem pad_states : (suffixStates profile).length = 28 := by decide +kernel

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


#print axioms outward_one_side
end Berstein.R46Guard
