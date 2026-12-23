import R7Point
import ProfilePaths

namespace Berstein.R7CrossingWitness
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.PrefixPath
open Berstein.R7Point Berstein.ProfilePaths Berstein.UnrestrictedTail Berstein.Splice20

def leftArm : Word := leftPrefix ++ List.replicate 12 two ++ [three]

def sequence : BiSequence := rooted (digits leftArm) (digits rightPrefix)

def crossing : Word :=
  List.replicate 12 two ++ [three,three,one,one,one,three,one,two,one,three] ++
    List.replicate 12 two

theorem witness_inward :
    (5098977320386654699534 / 12310020203299183845997 : ℝ) <
      value 0 (outwardRight sequence (-18)) := by
  have h : pref (outwardRight sequence (-18)) crossing.length = crossing := by decide +kernel
  rw [value_zero_eq_tailMap_prefix (outwardRight sequence (-18)) crossing.length]
  change _ < tailMap (pref _ _) _
  rw [h]
  exact r7_crossing_exceeds_old (value_zero_mem_Icc _)

/-- A concrete arm-wise legal R7 stream contradicts the old inward bound
at a noncentral 3 outside the old radius. It does not contradict the
released interval or the corrected all-position bound. -/
theorem witness :
    (∀ z, (sequence z).val ≤ 3) ∧
    (∀ z d, rootAt r7 z = some d → (sequence z).val = d) ∧
    ArmAvoidance r7 (fun z => (sequence z).val) ∧
    (sequence (-18)).val = 3 ∧
    (5098977320386654699534 / 12310020203299183845997 : ℝ) <
      value 0 (outwardRight sequence (-18)) := by
  have ht := root_ternary (digits leftArm) (digits rightPrefix)
    (digits_ternary _ (by decide +kernel)) (digits_ternary _ (by decide +kernel))
  have hf := root_fixed r7 (digits leftArm) (digits rightPrefix)
    (smallerRoot r7.leftRoot leftArm (digits leftArm) (by decide +kernel) (rootPref leftArm))
    (smallerRoot r7.rightRoot rightPrefix (digits rightPrefix) (by decide +kernel) (rootPref rightPrefix))
  have ne : ∀ b ∈ r7.bans, b ≠ [] := by simp [r7]
  have rev : ∀ b ∈ r7.bans, b.reverse ∈ r7.bans := by
    intro b hb
    simp [r7] at hb
    rcases hb with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel
  have ban := root_avoids r7 (digits leftArm) (digits rightPrefix) ne rev
    (tail_legal leftArm (by decide +kernel) (by decide +kernel))
    (tail_legal rightPrefix (by decide +kernel) (by decide +kernel))
  exact ⟨ht,hf,ban,by decide +kernel,witness_inward⟩

theorem corrected_bound_on_witness :
    localValue sequence (-18) ≤ (r7.cap : ℝ) := by
  have E : leftDigits sequence (-18) = outwardLeft sequence (-18) := by
    funext i; unfold leftDigits outwardLeft; congr 1; omega
  have F : rightDigits sequence (-18) = outwardRight sequence (-18) := by
    funext i; unfold rightDigits outwardRight; congr 1; omega
  simpa only [localValue,E,F] using all_noncentral r7 sequence witness.1 witness.2.1
    witness.2.2.1 (by decide +kernel) (receipts_of_totalReplay _ _ r7_guard_kernel) (-18) (by decide)

#print axioms witness
#print axioms corrected_bound_on_witness
end Berstein.R7CrossingWitness
