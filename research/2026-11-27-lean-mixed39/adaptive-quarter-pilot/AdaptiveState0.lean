import AdaptiveTransportData

namespace Berstein.AdaptiveQuarter
open Berstein QBounds

/-- For the actual state-zero transport, no overlap bounds are assumed.
    Shape and extremal tail enclosures, derivative enclosures, and the
    relation to the symbolic graph are the remaining semantic input. -/
theorem sample_state0 {ratio z leftShape rightShape : ℝ}
    (hr : ratio ∈ Set.Icc (rho ^ (-408 : ℤ)) (rho ^ (-404 : ℤ)))
    (hl : sampleShape.mem leftShape) (hh : sampleShape.mem rightShape)
    {X Y : Nat → ℝ}
    (hX : ∀ i, (sampleTails i).mem (X i))
    (hY : ∀ i, (sampleTails i).mem (Y i))
    (dx dy' : Hop → ℝ)
    (hd : ∀ p ∈ samples, ∀ h ∈ p.hops,
      dx h ∈ Set.Icc (dy h.xL : ℝ) (dy h.xU : ℝ) ∧
      dy' h ∈ Set.Icc (dy h.yL : ℝ) (dy h.yU : ℝ))
    (hz : z ∈ Set.Icc
      (evalState0 ratio (modelCoords leftShape X) (modelCoords rightShape Y) 0 0 28)
      (evalState0 ratio (modelCoords leftShape X) (modelCoords rightShape Y) 0 0 29)) :
    let eval := evalState0 ratio (modelCoords leftShape X) (modelCoords rightShape Y)
    ∃ p ∈ samples, ∃ h ∈ p.hops,
      z ∈ Set.Icc (eval h.lm h.rm h.first) (eval h.lm h.rm h.stop) ∧
      ∃ i : ℕ, ∃ hi : i < h.masks.length,
        ratio * (dy' h / dx h) ∈
          Set.Icc (rho ^ (4*(h.a+i))) (rho ^ (4*(h.a+i+1))) ∧
        ∀ j : ℕ, h.first ≤ j → j < h.stop →
          (h.masks.get ⟨i, hi⟩).testBit j = true := by
  have hratio0 : 0 ≤ ratio := (zpow_pos rho_pos (-408)).le.trans hr.1
  exact sample_conditional hr _ dx dy' hz (fun p hp =>
    sampleState0_local p hp hratio0 hl hh hX hY) hd

#print axioms sample_state0

end Berstein.AdaptiveQuarter
