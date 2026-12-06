import OutwardSharpAlgebra

namespace Berstein.OutwardGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases
open Berstein.UnrestrictedTail Berstein.FastGuard

def testFloor : ℚ := 5466845879195051613/1250000000000000000

def exceptionL₁ : Word :=
  [one,two,one,two,one,two,one,three,one,one,one,three,two,three,one,three,two,two]
def exceptionL₂ : Word := largerPre
def exceptionR : Word := commonPre

def exceptionalForward (l r : Word) : Bool :=
  decide (l = exceptionL₁ ∧ r = exceptionR) ||
    decide (l = exceptionL₂ ∧ r = exceptionR)

def exceptional (refl : Bool) (l r : Word) : Bool :=
  match refl with
  | false => exceptionalForward l r
  | true => exceptionalForward r l

def validate (bad : Word → Word → Bool) (encoded : String) : Bool :=
  match parse 37 encoded.toList with
  | some (t,[]) => checkFast 18 bad 3 testFloor [] [] t
  | _ => false

theorem validate_sound (bad : Word → Word → Bool) (encoded : String)
    (h : validate bad encoded = true)
    (u v : ℕ → PartialQuotient)
    (hu : ∀ n, (u n).val ≤ 3) (hv : ∀ n, (v n).val ≤ 3)
    (hl : ∀ i ≤ 18, ∀ j ≤ 18, bad (pref u i) (pref v j) = false) :
    (3 : ℝ) + value 0 u + value 0 v ≤ (testFloor : ℝ) := by
  unfold validate at h
  split at h
  · rename_i t ht
    rw [checkFast_eq] at h
    have H := check_sound 18 bad 3 testFloor u v hu hv hl t 0 (by decide) 0 (by decide)
    norm_num at H
    exact H (by simpa [pref] using h)
  · simp at h

theorem exceptional_has_full_length (refl : Bool) (u v : ℕ → PartialQuotient) (i j : ℕ)
    (he : exceptional refl (pref u i) (pref v j) = true) :
    i = 18 ∧ j = 18 := by
  have e1 : exceptionL₁.length = 18 := by decide +kernel
  have e2 : exceptionL₂.length = 18 := by decide +kernel
  have e3 : exceptionR.length = 18 := by decide +kernel
  cases refl <;> simp only [exceptional,exceptionalForward,Bool.or_eq_true,decide_eq_true_eq] at he
  all_goals
    rcases he with ⟨a,b⟩ | ⟨a,b⟩
    all_goals
      have ha := congrArg List.length a
      have hb := congrArg List.length b
      simp only [prefix_length,e1,e2,e3] at ha hb
      exact ⟨by omega, by omega⟩

def orientation (refl : Bool) : Profile :=
  if refl then reversed profile else profile

def bulkBad (refl : Bool) (l r : Word) : Bool :=
  reject (orientation refl) none l r || exceptional refl l r

theorem bulk_classify (refl : Bool) (encoded : String)
    (h : validate (bulkBad refl) encoded = true)
    (u v : ℕ → PartialQuotient)
    (hu : ∀ n, (u n).val ≤ 3) (hv : ∀ n, (v n).val ≤ 3)
    (hl : ∀ i ≤ 18, ∀ j ≤ 18,
      reject (orientation refl) none (pref u i) (pref v j) = false) :
    (3 : ℝ) + value 0 u + value 0 v ≤ (testFloor : ℝ) ∨
      exceptional refl (pref u 18) (pref v 18) = true := by
  by_cases hex : exceptional refl (pref u 18) (pref v 18) = true
  · exact Or.inr hex
  · left
    apply validate_sound _ _ h u v hu hv
    intro i hi j hj
    have hn : exceptional refl (pref u i) (pref v j) = false := by
      apply Bool.eq_false_iff.mpr
      intro h
      obtain ⟨rfl,rfl⟩ := exceptional_has_full_length refl u v i j h
      exact hex h
    simp [bulkBad,hl i hi j hj,hn]

#print axioms validate_sound
#print axioms bulk_classify
end Berstein.OutwardGuard
