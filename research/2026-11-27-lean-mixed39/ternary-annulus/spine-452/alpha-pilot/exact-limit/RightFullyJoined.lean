import RightAlphaEndpoint
import RightFixedJoined
import RightFixedEntries

namespace Berstein.RightAnnulus
open Berstein.GraphCertificate Berstein.TernaryGraphLift Berstein.SemanticAtlas
open Berstein.RightFixedAccept Berstein.RightFixedJoined

theorem finite_right_exact :
    Berstein.RightFixedEntries.exactSpan.hi = finiteRight := by decide +kernel

/-- The right attachment uses the same 30-state length-four successor
archive for its finite part and all periodic levels. The left spine
can be connected at the exact shared rational if its own proof has passed. -/
theorem fully_joined_right {I : Input} {D : Atlas} {A : ByteArray}
    (G0 : Good I D Berstein.RightGraftCollars.profile)
    (G1 : Good I D annulusProfile)
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (checks : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I A g (cells g) = true)
    (fixed : List CertRoot)
    (fixPass : checkSpan I D A Berstein.RightFixedEntries.exactSpan fixed = true)
    (fixedLink : links fixed = true)
    (a : CertifiedSeed) (as : List CertifiedSeed) (pass : checkClosedData I D A a as = true)
    (lo : ℝ)
    (left : Set.Icc lo (Berstein.RightFixedEntries.exactSpan.lo : ℝ) ⊆ spectralTarget) :
    Set.Icc lo limitHeight ⊆ spectralTarget := by
  have h : Set.Icc (Berstein.RightFixedEntries.exactSpan.lo : ℝ)
      (Berstein.RightFixedEntries.exactSpan.hi : ℝ) ⊆ spectralTarget :=
    span_both I D A Berstein.RightFixedEntries.exactSpan fixed G0
      (by intro b hb; exact ne_bans b hb)
      prep cells checks fixPass fixedLink (by norm_num [Berstein.RightFixedEntries.exactSpan])
  have chain : Set.Icc lo (finiteRight : ℝ) ⊆ spectralTarget := by
    intro t ht
    by_cases S : t ≤ (Berstein.RightFixedEntries.exactSpan.lo : ℝ)
    · exact left ⟨ht.1,S⟩
    · have H : t ≤ (Berstein.RightFixedEntries.exactSpan.hi : ℝ) := by
        rw [finite_right_exact]
        exact ht.2
      exact h ⟨(lt_of_not_ge S).le,H⟩
  exact right_with_exact_limit G1 prep cells checks a as pass lo chain

#print axioms fully_joined_right
end Berstein.RightAnnulus
