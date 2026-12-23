import GapEndpointLagrange
import GapClassicalExclusion

namespace Berstein.GapExclusion

/-- Maximal gap for each of the actual, classical Markov and Lagrange spectra.
The endpoint definitions are periodic continued-fraction values. -/
theorem maximal_common_gap :
    alpha < beta ∧ alpha ∈ markovSpectrum ∧ beta ∈ markovSpectrum ∧
      alpha ∈ Perron.classicalSpectrum ∧ beta ∈ Perron.classicalSpectrum ∧
      Disjoint (Set.Ioo alpha beta) markovSpectrum ∧
      Disjoint (Set.Ioo alpha beta) Perron.classicalSpectrum :=
  ⟨gapOrder.2.1, alpha_member_markov, beta_member_markov,
    GapEndpointSplice.alpha_member_classical, GapEndpointSplice.beta_member_classical,
    open_gap_markov, GapClassicalDigits.open_gap_classical⟩

-- Copying beta's seam phase to alpha is not sound; the digits disagree.
example : GapGreedy.get alphaEntry.left.cycle 10 ≠
    GapGreedy.get alphaEntry.right.cycle 2 := by decide +kernel

#print axioms maximal_common_gap
end Berstein.GapExclusion
