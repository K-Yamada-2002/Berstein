import SecondProfile

namespace Berstein.SecondGuard
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
open Berstein.UnrestrictedTail Berstein.FastGuard

def exceptionalForward (l r : Word) : Bool :=
  decide (l = exceptionL ∧ r = exceptionR)

def exceptional (refl : Bool) (l r : Word) : Bool :=
  match refl with
  | false => exceptionalForward l r
  | true => exceptionalForward r l

def validate (bad : Word → Word → Bool) (t : Tree) : Bool :=
  checkFast 24 bad 3 testFloor [] [] t

theorem validate_sound (bad : Word → Word → Bool) (t : Tree)
    (h : validate bad t = true)
    (u v : ℕ → PartialQuotient)
    (hu : ∀ n, (u n).val ≤ 3) (hv : ∀ n, (v n).val ≤ 3)
    (hl : ∀ i ≤ 24, ∀ j ≤ 24, bad (pref u i) (pref v j) = false) :
    (3 : ℝ) + value 0 u + value 0 v ≤ (testFloor : ℝ) := by
  unfold validate at h
  rw [checkFast_eq] at h
  have H := check_sound 24 bad 3 testFloor u v hu hv hl t 0 (by decide) 0 (by decide)
  norm_num at H
  exact H (by simpa [pref] using h)

/-- Combine independently reduced child checks without unfolding them. -/
theorem left_ok (bad : Word → Word → Bool) (l r : Word) (a b c : Tree)
    (h : l.length < 24)
    (ha : checkFast 24 bad 3 testFloor (l++[one]) r a = true)
    (hb : checkFast 24 bad 3 testFloor (l++[two]) r b = true)
    (hc : checkFast 24 bad 3 testFloor (l++[three]) r c = true) :
    checkFast 24 bad 3 testFloor l r (.left a b c) = true := by
  simp only [checkFast,h,decide_true,ha,hb,hc,Bool.and_self]

theorem right_ok (bad : Word → Word → Bool) (l r : Word) (a b c : Tree)
    (h : r.length < 24)
    (ha : checkFast 24 bad 3 testFloor l (r++[one]) a = true)
    (hb : checkFast 24 bad 3 testFloor l (r++[two]) b = true)
    (hc : checkFast 24 bad 3 testFloor l (r++[three]) c = true) :
    checkFast 24 bad 3 testFloor l r (.right a b c) = true := by
  simp only [checkFast,h,decide_true,ha,hb,hc,Bool.and_self]

theorem exceptional_has_full_length (refl : Bool) (u v : ℕ → PartialQuotient) (i j : ℕ)
    (he : exceptional refl (pref u i) (pref v j) = true) :
    i = 24 ∧ j = 24 := by
  have e1 : exceptionL.length = 24 := by decide +kernel
  have e2 : exceptionR.length = 24 := by decide +kernel
  cases refl <;> simp only [exceptional,exceptionalForward,decide_eq_true_eq] at he
  all_goals
    obtain ⟨a,b⟩ := he
    have ha := congrArg List.length a
    have hb := congrArg List.length b
    simp only [prefix_length,e1,e2] at ha hb
    exact ⟨by omega, by omega⟩

def orientation (refl : Bool) : Profile :=
  if refl then reversed profile else profile

def bulkBad (refl : Bool) (l r : Word) : Bool :=
  reject (orientation refl) none l r || exceptional refl l r

theorem bulk_classify (refl : Bool) (encoded : Tree)
    (h : validate (bulkBad refl) encoded = true)
    (u v : ℕ → PartialQuotient)
    (hu : ∀ n, (u n).val ≤ 3) (hv : ∀ n, (v n).val ≤ 3)
    (hl : ∀ i ≤ 24, ∀ j ≤ 24,
      reject (orientation refl) none (pref u i) (pref v j) = false) :
    (3 : ℝ) + value 0 u + value 0 v ≤ (testFloor : ℝ) ∨
      exceptional refl (pref u 24) (pref v 24) = true := by
  by_cases hex : exceptional refl (pref u 24) (pref v 24) = true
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
end Berstein.SecondGuard
