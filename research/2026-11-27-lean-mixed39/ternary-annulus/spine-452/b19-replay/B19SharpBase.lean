import B19GuardBase
import B19Bracket
import SecondWindows

namespace Berstein.B19Sharp
open HallRay.ContinuedFraction Berstein.GuardTree Berstein.GuardCases Berstein.OutwardGuard
open Berstein.UnrestrictedTail Berstein.FastGuard Berstein.PeriodicLabels
set_option maxRecDepth 9000
set_option maxHeartbeats 0

abbrev profile := B19Guard.profile
def testFloor : ℚ := 437347324126200887870633421106 / 100000000000000000000000000000
def testProfile : Profile := {profile with cap := testFloor}

def inwardLabel : Label :=
  prepend [one,two,one,two,one,two,one,three,two] ⟨[],[three,one,three,two]⟩
def commonLabel : Label :=
  ⟨[],[one,one,one,three,one,two,one,two,one,two,one,two,one,three]⟩
def exceptionL : Word := pref (digit inwardLabel) 24
def exceptionR : Word := pref (digit commonLabel) 24

def exceptional (refl : Bool) (l r : Word) : Bool :=
  decide (24 ≤ l.length ∧ 24 ≤ r.length) &&
    if refl then decide (l.take 24 = exceptionR ∧ r.take 24 = exceptionL)
    else decide (l.take 24 = exceptionL ∧ r.take 24 = exceptionR)

def oriented (refl : Bool) : Profile := if refl then reversed testProfile else testProfile
def bulkBad (refl : Bool) (l r : Word) : Bool :=
  reject (oriented refl) none l r || exceptional refl l r

def pointBad (k : ℤ) (l r : Word) : Bool :=
  reject testProfile (some k) l r ||
    (decide (k < -24 ∨ 24 < k) && exceptional (decide (k < 0)) l r)

def validate (bad : Word → Word → Bool) (s : String) : Bool :=
  match Berstein.GuardCases.parse 65 s.toList with
  | some (t,[]) => checkFast 32 bad 3 testFloor [] [] t
  | _ => false

theorem validate_sound (bad : Word → Word → Bool) (s : String)
    (h : validate bad s = true) (u v : ℕ → PartialQuotient)
    (hu : ∀ n, (u n).val ≤ 3) (hv : ∀ n, (v n).val ≤ 3)
    (hl : ∀ i ≤ 32, ∀ j ≤ 32, bad (pref u i) (pref v j) = false) :
    (3 : ℝ) + value 0 u + value 0 v ≤ (testFloor : ℝ) := by
  unfold validate at h
  split at h
  · rename_i t ht
    rw [checkFast_eq] at h
    have H := check_sound 32 bad 3 testFloor u v hu hv hl t 0 (by decide) 0 (by decide)
    norm_num at H
    exact H (by simpa [pref] using h)
  · simp at h

theorem pref_take_le (u : ℕ → PartialQuotient) {i : ℕ} (h : 24 ≤ i) :
    (pref u i).take 24 = pref u 24 := by
  simp [pref, ← List.map_take, List.take_range, min_eq_left h]

theorem exceptional_lift (refl : Bool) (u v : ℕ → PartialQuotient) (i j : ℕ)
    (h : exceptional refl (pref u i) (pref v j) = true) :
    exceptional refl (pref u 24) (pref v 24) = true := by
  unfold exceptional at *
  obtain ⟨h₁,h₂⟩ := Bool.and_eq_true_iff.mp h
  obtain ⟨hi,hj⟩ : 24 ≤ i ∧ 24 ≤ j := by simpa [prefix_length] using h₁
  have h₀ : decide (24 ≤ (pref u 24).length ∧ 24 ≤ (pref v 24).length) = true := by
    simp [prefix_length]
  rw [h₀, Bool.true_and]
  simpa [pref_take_le u hi,pref_take_le v hj,pref_take_le u (le_refl _),pref_take_le v (le_refl _)] using h₂

theorem exception_words (refl : Bool) (u v : ℕ → PartialQuotient)
    (h : exceptional refl (pref u 24) (pref v 24) = true) :
    if refl then pref u 24 = exceptionR ∧ pref v 24 = exceptionL
    else pref u 24 = exceptionL ∧ pref v 24 = exceptionR := by
  cases refl <;> simpa [exceptional,prefix_length,pref_take_le u (le_refl _),
    pref_take_le v (le_refl _)] using h

theorem classify (legal : Word → Word → Bool) (use refl : Bool) (s : String)
    (h : validate (fun l r => legal l r || (use && exceptional refl l r)) s = true)
    (u v : ℕ → PartialQuotient)
    (hu : ∀ n, (u n).val ≤ 3) (hv : ∀ n, (v n).val ≤ 3)
    (hl : ∀ i ≤ 32, ∀ j ≤ 32, legal (pref u i) (pref v j) = false) :
    ((3 : ℝ) + value 0 u + value 0 v ≤ (testFloor : ℝ)) ∨
      (use = true ∧ exceptional refl (pref u 24) (pref v 24) = true) := by
  by_cases e : use = true ∧ exceptional refl (pref u 24) (pref v 24) = true
  · exact Or.inr e
  · left
    apply validate_sound _ _ h u v hu hv
    intro i hi j hj
    rw [hl i hi j hj,Bool.false_or]
    apply Bool.eq_false_iff.mpr
    intro z
    obtain ⟨a,b⟩ := Bool.and_eq_true_iff.mp z
    exact e ⟨a,exceptional_lift refl u v i j b⟩

#print axioms classify
end Berstein.B19Sharp
