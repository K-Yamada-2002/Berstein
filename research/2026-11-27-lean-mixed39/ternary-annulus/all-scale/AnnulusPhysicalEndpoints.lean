import AnnulusExactCuts

namespace Berstein.AnnulusAddresses
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryGraphLift
open HallRay.ContinuedFraction

variable {I : Input} {D : Atlas} {p : Berstein.GuardCases.Profile}

/-- A physical row's graph anchor is its empty-transition lower label, not
necessarily the smaller raw tail (the arm can reverse the order). -/
theorem anchor_from_checked_lower (G : Good I D p) (i : Nat) (hi : i < I.states)
    (w : Word) (x : ℝ) (h : G.model.raw i (move I i 0).lowerId = x) :
    anchorDen G.model i w = (mobiusCoeffs w).C + (mobiusCoeffs w).D * x := by
  unfold anchorDen
  rw [← G.model.emptyIdx i hi, h]

/-- Assemble one interpolated ordinate exactly from the two physical endpoint
values. This is affine normalization at an arbitrary insertion scale. -/
theorem endAt_from_exact_endpoints (G : Good I D p) (i : Nat) (w : Word)
    (a b h q θ : ℝ)
    (ha : tailMap w (G.model.raw i (move I i 0).lowerId) = h+q*a)
    (hb : tailMap w (G.model.raw i (move I i 0).upperId) = h+q*b) :
    endAt G.model i w θ = h + q * Berstein.DirectChart.mix θ a b := by
  rw [endAt, ha, hb]
  unfold Berstein.DirectChart.mix
  ring

theorem joinAt_from_exact_four_endpoints (G : Good I D p)
    (l r : Nat) (u v : Word) (a b c d hl hr q θ : ℝ)
    (ha : tailMap u (G.model.raw l (move I l 0).lowerId) = hl+q*a)
    (hb : tailMap u (G.model.raw l (move I l 0).upperId) = hl+q*b)
    (hc : tailMap v (G.model.raw r (move I r 0).lowerId) = hr+q*c)
    (hd : tailMap v (G.model.raw r (move I r 0).upperId) = hr+q*d) :
    joinAt G.model l r u v θ =
      (3+hl+hr) + q * (Berstein.DirectChart.mix θ a b + Berstein.DirectChart.mix θ c d) := by
  rw [joinAt, endAt_from_exact_endpoints G l u a b hl q θ ha hb,
    endAt_from_exact_endpoints G r v c d hr q θ hc hd]
  ring

/-- Fuse the real-row constructor with the four endpoint formulae. The
two certified grid knots stay attached to the physical row throughout. -/
theorem address_constructs_scaled_band {A : ByteArray} {z : Address}
    (G : Good I D p) (h : addrCheck I A z = true)
    (u v : Word) (hu : G.model.ok z.left u) (hv : G.model.ok z.right v)
    (q e DL DR a b c d hl hr : ℝ) (hq : 0 < q)
    (hDL : anchorDen G.model z.left u / q = DL)
    (hDR : anchorDen G.model z.right v / q = DR)
    (hbin : (DL/DR)^2 ∈ Set.Icc (seedCut z.exp : ℝ) (seedCut (z.exp+1) : ℝ))
    (ha : tailMap u (G.model.raw z.left (move I z.left 0).lowerId) = hl+e*a)
    (hb : tailMap u (G.model.raw z.left (move I z.left 0).upperId) = hl+e*b)
    (hc : tailMap v (G.model.raw z.right (move I z.right 0).lowerId) = hr+e*c)
    (hd : tailMap v (G.model.raw z.right (move I z.right 0).upperId) = hr+e*d) :
    let f := fun θ : ℝ => (3+hl+hr) + e *
      (Berstein.DirectChart.mix θ a b + Berstein.DirectChart.mix θ c d)
    ∃ s : RealRow I G.model A, s.left = u ∧ s.right = v ∧
      s.target = Set.Icc (f (((z.j-1 : Nat) : ℚ)/32 : ℚ))
        (f (((z.j+1 : Nat) : ℚ)/32 : ℚ)) := by
  obtain ⟨s,hs,ht,he⟩ := address_constructs_row_by_exp G h u v hu hv q DL DR hq hDL hDR hbin
  refine ⟨s,hs,ht,?_⟩
  rw [he, joinAt_from_exact_four_endpoints G z.left z.right u v a b c d hl hr e _ ha hb hc hd,
    joinAt_from_exact_four_endpoints G z.left z.right u v a b c d hl hr e _ ha hb hc hd]

#print axioms address_constructs_scaled_band

#print axioms anchor_from_checked_lower
#print axioms joinAt_from_exact_four_endpoints
end Berstein.AnnulusAddresses
