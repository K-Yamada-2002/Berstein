import AdaptiveWindowGuard
import Berstein.Markov

namespace Berstein.AdaptiveQuarter
open HallRay.ContinuedFraction

/-- The certificate for a position is a radius and the directed rational
    upper bound for the two finite outward words that actually occur there. -/
def checkedPosition (A : BiSequence) (j : Int) (radius : Nat) (cap : ℚ) : Bool :=
  finitePerronCheck (A j).val
    ((List.range radius).map (fun n => (leftDigits A j n).val))
    ((List.range radius).map (fun n => (rightDigits A j n).val)) cap

theorem checkedPosition_sound {A : BiSequence} {j : Int} {radius : Nat} {cap : ℚ}
    (ht : ∀ j, (A j).val ≤ 3) (h : checkedPosition A j radius cap = true) :
    localValue A j ≤ (cap : ℝ) := by
  let l := (List.range radius).map (fun n => (leftDigits A j n).val)
  let r := (List.range radius).map (fun n => (rightDigits A j n).val)
  change finitePerronCheck (A j).val l r cap = true at h
  exact finitePerronCheck_sound
    (fun n => ht (j-(n:ℤ)-1)) (fun n => ht (j+(n:ℤ)+1))
    (by simp [l]) (by simp [r]) h

/-- One global statement consumes checked finite windows at every
    noncentral site and links them to the existing Markov definition.
    Certificate generation and exhaustiveness are separate obligations;
    accepting only a finite sample of sites does not prove this premise. -/
theorem markedValue_mem_markov_of_windows (A : BiSequence) (center : Int)
    (cap : ℚ) (ht : ∀ j, (A j).val ≤ 3) (hmark : (cap : ℝ) ≤ localValue A center)
    (windows : ∀ j, j ≠ center → ∃ radius, checkedPosition A j radius cap = true) :
    localValue A center ∈ markovSpectrum := by
  apply mem_markovSpectrum_of_dominant
  intro j
  by_cases h : j = center
  · simp [h]
  · obtain ⟨r,hr⟩ := windows j h
    exact (checkedPosition_sound ht hr).trans hmark

#print axioms checkedPosition_sound
#print axioms markedValue_mem_markov_of_windows
end Berstein.AdaptiveQuarter
