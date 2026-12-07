import SecondUpper
import FlexibleFamilyPerron
import SuffixTransport

namespace Berstein.SecondGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
open Berstein.Pad20 Berstein.SuffixTransport Berstein.FlexibleFamily
set_option maxRecDepth 9000
set_option maxHeartbeats 0
def padContexts : List (List Nat) := [[3,1,1,1,3,1,2,1,2,1,2,1,3,1,1,1,3,1,2,1,2,1],[3,1,1,1,3,1,2,1,2,1,2,1,3,1],[3,1,2,1,3,1],[2,1,3,1]]
def choosePad (w : List Nat) : Nat :=
  if padContexts.any (fun p => p.isSuffixOf w) then 1 else 2

def checkAllPads : Bool :=
  (suffixStates profile).all (fun s => !hasBan profile (s ++ (choosePad s :: sep64)))

theorem check_all_pads : checkAllPads = true := by decide +kernel
theorem pad_states_count : (suffixStates profile).length = 53 := by decide +kernel
theorem new_pad_required : hasBan profile ([3,1,1,1,3,1,2,1,2,1,2,1,3,1,1,1,3,1,2,1,2,1] ++ (2 :: sep64)) = true := by decide +kernel
theorem pad_digit (w : List Nat) : 1 ≤ choosePad w ∧ choosePad w ≤ 3 := by
  unfold choosePad
  split <;> decide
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
    Avoids profile (w ++ (choosePad w :: sep64)) := by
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
  have completePad (p : List Nat) (hp : p ∈ padContexts) : p ∈ suffixStates profile := by
    simp [padContexts] at hp
    rcases hp with rfl | rfl | rfl | rfl <;> decide +kernel
  have eqAny :
      padContexts.any (fun p => p.isSuffixOf w) = padContexts.any (fun p => p.isSuffixOf c) := by
    apply Bool.eq_iff_iff.mpr
    simp only [List.any_eq_true]
    constructor <;> intro ⟨p,hp,hb⟩
    · exact ⟨p,hp,(same p (completePad p hp)) ▸ hb⟩
    · exact ⟨p,hp,(same p (completePad p hp)).symm ▸ hb⟩
  have e : choosePad w = choosePad c := by unfold choosePad; rw [eqAny]
  have legal : Avoids profile (c ++ (choosePad c :: sep64)) := by
    exact (noBan_iff _ _).mp
      (by simpa using List.all_eq_true.mp check_all_pads c hs.1)
  apply legal_extend profile c w _ ⟨hcw,complete⟩ hw
  · rw [e]
    exact legal
  · simp [profile]

/-- An infix no longer than the separator cannot see non-separator
digits in both longer words. -/

theorem ready : Ready profile peakCap choosePad := by
  refine ⟨profile_nonempty, ?_, ?_, ?_, ?_, ?_, pad_digit, outward_one_side, noncentral_sharper⟩
  · intro b hb
    simp [profile] at hb
    rcases hb with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel
  · simp [profile,sep64]
  · decide +kernel
  · decide +kernel
  · exact lt_of_lt_of_le (by norm_num [testFloor]) rational_test_le_exact

#print axioms check_all_pads
#print axioms ready
end Berstein.SecondGuard
