import Mixed39Markov
import Mixed39SpliceLegal

namespace Berstein.Mixed39

open HallRay.ContinuedFraction
open Guard Splice Markov

/-- The Lagrange spectrum in the one-sided continued-fraction formulation,
restricting the input digits to 1, 2, or 3. Equality with the classical
Diophantine approximation formulation is not asserted here. -/
def ternaryPerronSpectrum : Set ℝ :=
  { t | ∃ s : Nat → PartialQuotient, (∀ n, (s n).val ≤ 3) ∧
    Filter.limsup (oneSidedHeight s) Filter.atTop = t }

def realizedByMixedArms (t : ℝ) : Prop :=
  ∃ (u v : Nat → PartialQuotient) (i j : Nat),
    RootFamily (natPrefix u i) (natPrefix v j) ∧
    (∀ k, (u k).val ≤ 3) ∧ (∀ k, (v k).val ≤ 3) ∧
    (∀ k, hasBan (natPrefix u k) = false) ∧ (∀ k, hasBan (natPrefix v k) = false) ∧
    t = markedHeight u v

theorem spectral_mem_of_realization {t : ℝ} (h : realizedByMixedArms t)
    (hcut : (cutoff : ℝ) ≤ t) : t ∈ markovSpectrum ∩ ternaryPerronSpectrum := by
  obtain ⟨u,v,i,j,hr,hu,hv,hlu,hlv,rfl⟩ := h
  exact ⟨realized_arms_mem_markovSpectrum u v i j hr hu hv hlu hlv hcut,
    ⟨spliceDigits u v, fun n => spliceDigits_le u v n hu hv,
      splice_realizes_height u v hu hv hlu hlv i j hr hcut⟩⟩

/-- The formal proof's last missing substantial geometric premise is isolated:
realization by an eligible arm pair for each point of the interval.
This theorem does not assert that the graph provides it. -/
theorem target_mem_of_realization
    (hreal : ∀ t ∈ Set.Icc (43775/10000 : ℝ) (444537/100000 : ℝ),
      realizedByMixedArms t) :
    Set.Icc (43775/10000 : ℝ) (444537/100000 : ℝ) ⊆
      markovSpectrum ∩ ternaryPerronSpectrum := by
  intro t ht
  refine spectral_mem_of_realization (hreal t ht) ?_
  have hlow : (43775/10000 : ℝ) ≤ t := ht.1
  have hc : ((cutoff : ℚ) : ℝ) = 1751/400 := by norm_num [cutoff]
  rw [hc]
  linarith

#print axioms spectral_mem_of_realization
#print axioms target_mem_of_realization
end Berstein.Mixed39
