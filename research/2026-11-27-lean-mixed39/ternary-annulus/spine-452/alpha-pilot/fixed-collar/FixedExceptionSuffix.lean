import SuffixTransport

namespace Berstein.FixedExceptionSuffix
open Berstein.GuardCases Berstein.SuffixTransport

/-- Keep the frozen initial exceptions separate from the legal suffix,
which must include enough of the core to control boundary-crossing words. -/
structure LegalCut (p : Profile) (frozen collar appended context : List Nat) : Prop where
  lengthBound : ∀ b ∈ p.bans, b.length ≤ collar.length + 1
  legal : Avoids p (collar ++ appended)
  summary : Summary p context (collar ++ appended)

/-- Old exceptions do not enter the transition check; the entire live
collar is still used to prevent new forbidden occurrences across the seam. -/
theorem step {p : Profile} {frozen collar appended c e d : List Nat}
    (s : LegalCut p frozen collar appended c)
    (h : checkStep p c e d = true)
    (ne : ∀ b ∈ p.bans, b ≠ []) :
    LegalCut p frozen collar (appended ++ e) d := by
  have H := checkStep_sound p c e d (collar ++ appended) h s.legal s.summary ne
  exact ⟨s.lengthBound,by simpa only [List.append_assoc] using H.1,
    by simpa only [List.append_assoc] using H.2⟩

/-- Every occurrence that uses at least one newly appended digit
lies in the checked collar and hence cannot be forbidden. -/
theorem no_new_occurrence {p : Profile} {frozen collar appended context : List Nat}
    (s : LegalCut p frozen collar appended context)
    (i : Nat) (hi : i < (frozen ++ (collar ++ appended)).length)
    (b : List Nat) (hb : b ∈ p.bans) (touch : frozen.length + collar.length < i+b.length) :
    (((frozen ++ (collar ++ appended)).drop i).take b.length) ≠ b := by
  have le : frozen.length ≤ i := by have h := s.lengthBound b hb; omega
  have J : i - frozen.length < (collar ++ appended).length := by
    rw [List.length_append] at hi
    omega
  have Drop : frozen.drop i = [] := List.drop_eq_nil_of_le le
  rw [List.drop_append, Drop, List.nil_append]
  exact s.legal (i-frozen.length) J b hb

/-- Start with an empty appended part. All forbidden words are length 5
for the right graft table, so the last four core digits are legal even
if the full finite core has an exception. -/
theorem start_five {p : Profile} {frozen collar context : List Nat}
    (five : ∀ b ∈ p.bans, b.length = 5) (four : collar.length = 4)
    (summary : Summary p context collar) :
    LegalCut p frozen collar [] context := by
  refine ⟨fun b hb => by simp [five b hb,four],?_,by simpa using summary⟩
  rw [List.append_nil]
  intro i _ b hb h
  have h' := congrArg List.length h
  simp only [List.length_take,List.length_drop,five b hb,four] at h'
  omega

#print axioms step
#print axioms no_new_occurrence
#print axioms start_five
end Berstein.FixedExceptionSuffix
