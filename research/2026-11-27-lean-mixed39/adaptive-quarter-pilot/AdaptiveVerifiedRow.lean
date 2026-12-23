import AdaptiveRealizedHop
import AdaptivePackedMasks
import AdaptiveCylinderExtrema

namespace Berstein.AdaptiveQuarter
open Berstein QBounds
set_option maxRecDepth 50000
set_option maxHeartbeats 12000000

/-- A nonvacuous local coverage result for one real four-piece row, with a
    literal pair of prefixes and actual infinite CF anchors. The chosen
    hop has literal continuant/anchor semantics; its accepted sub-band
    bits refer to the indexed packed mask, not a supplied inequality.
    This is one inductive step, not recursive closure or a spectral claim. -/
theorem actual_adaptive_row {z : ℝ}
    (hz : z ∈ Set.Icc (physicalEval exampleRatio leftWord rightWord 0 0 28)
      (physicalEval exampleRatio leftWord rightWord 0 0 29)) :
    ∃ p ∈ samples, ∃ h ∈ p.hops, ∃ i : ℕ, ∃ mask : ℕ,
      z ∈ Set.Icc (physicalEval exampleRatio leftWord rightWord h.lm h.rm h.first)
        (physicalEval exampleRatio leftWord rightWord h.lm h.rm h.stop) ∧
      Nonempty (RealizedMove leftWord h.lm h.lg × RealizedMove rightWord h.rm h.rg) ∧
      MoveBounds h.lm h.lg ∧ MoveBounds h.rm h.rg ∧
      exampleRatio * (movedDerivative h.rm (matrixShapeQ rightWord : ℝ)
          (physicalTail 0) physicalChild / movedDerivative h.lm (matrixShapeQ leftWord : ℝ)
          (physicalTail 0) physicalChild) ∈ Set.Icc (rho ^ (4*(h.a+i))) (rho ^ (4*(h.a+i+1))) ∧
      readMask sampleByteSource h.lg h.rg (h.a+i) = some mask ∧
      ∀ j : ℕ, h.first ≤ j → j < h.stop → mask.testBit j = true := by
  have lpos : ∀ d ∈ leftExtension, 0 < d := by simp [leftExtension]
  have rpos : ∀ d ∈ rightExtension, 0 < d := by simp [rightExtension]
  have lf : chartFollow 1 leftExtension = some 0 := by decide +kernel
  have rf : chartFollow 1 rightExtension = some 0 := by decide +kernel
  obtain ⟨p,hp,h,hh,hz',i,hi,hr,hb⟩ :=
    realized_chart_row lpos rpos lf rf exampleRatio_physical_bin hz
  refine ⟨p,hp,h,hh,i,h.masks.get ⟨i,hi⟩,hz',?_,(actual_hop_endpoints hp hh).1,(actual_hop_endpoints hp hh).2,hr,sample_masks_from_bytes hp hh hi,hb⟩
  exact actual_hop_realized hp hh (by simp [leftWord,literalState0Seed,leftExtension])
    (by simp [rightWord,literalState0Seed,rightExtension])

#print axioms actual_adaptive_row
end Berstein.AdaptiveQuarter
