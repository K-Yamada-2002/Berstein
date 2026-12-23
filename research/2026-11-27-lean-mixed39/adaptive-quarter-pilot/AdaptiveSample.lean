import AdaptiveSampleData

/- One real row, not every row of the certificate. -/
namespace Berstein.AdaptiveQuarter

set_option maxRecDepth 50000
set_option maxHeartbeats 3000000

theorem sample0_ok : sample0.check = true := by decide +kernel
theorem sample1_ok : sample1.check = true := by decide +kernel
theorem sample2_ok : sample2.check = true := by decide +kernel
theorem sample3_ok : sample3.check = true := by decide +kernel

def samples : List Piece := [sample0,sample1,sample2,sample3]

def checkQuarterLayout (k : ℤ) (rows : List Piece) : Bool :=
  decide (rows.map (fun p => (p.s, p.t)) =
    [(4*k,4*k+1),(4*k+1,4*k+2),(4*k+2,4*k+3),(4*k+3,4*k+4)])

theorem layout_ok : checkQuarterLayout (-102) samples = true := by decide +kernel

theorem missing_quarter_reject :
    checkQuarterLayout (-102) [sample0,sample2,sample3] = false := by decide +kernel

theorem corrupted_mask_reject :
    ({sample0 with hops := sample0.hops.map (fun h => {h with masks := [0,0]})} : Piece).check
      = false := by decide +kernel

theorem cut_shift_reject :
    ({sample0 with u := sample0.u - 1} : Piece).check = false := by decide +kernel

theorem corrupted_overlap_reject :
    ({sample0 with finish := ⟨-1,0⟩} : Piece).check = false := by decide +kernel

theorem pieces_cover_ratio {r : ℝ} (hr : r ∈ Set.Icc (rho ^ (-408 : ℤ)) (rho ^ (-404 : ℤ))) :
    ∃ p ∈ samples, p.check = true ∧ r ∈ Set.Icc (rho ^ p.s) (rho ^ p.t) := by
  have h := @fourth_split (rho ^ (-408 : ℤ)) (rho ^ (-407 : ℤ)) (rho ^ (-406 : ℤ))
    (rho ^ (-405 : ℤ)) (rho ^ (-404 : ℤ)) r hr
  rcases h with h | h | h | h
  · exact ⟨_, by simp [samples], sample0_ok, h⟩
  · exact ⟨_, by simp [samples], sample1_ok, h⟩
  · exact ⟨_, by simp [samples], sample2_ok, h⟩
  · exact ⟨_, by simp [samples], sample3_ok, h⟩

/-- Real closure statement for atom 28 of geometry 0, at ratio bin −102.

    The hypotheses are the finite transport/difference claims and derivative
    enclosures for the actual geometry. They are not the parent-row coverage.
    The output names a donor, its child bin, and each required successor bit in
    that bin. Binding the enclosures and bit list to independently checked
    symbolic inputs, and iterating all rows to get an interval, are separate. -/
theorem sample_conditional {r z : ℝ}
    (hr : r ∈ Set.Icc (rho ^ (-408 : ℤ)) (rho ^ (-404 : ℤ)))
    (eval : Nat → Nat → Nat → ℝ)
    (hx hy : Hop → ℝ)
    (hz : z ∈ Set.Icc (eval 0 0 28) (eval 0 0 29))
    (hm : ∀ p ∈ samples, localBounds (eval 0 0 28) (eval 0 0 29)
      (p.hops.map (fun h => h.interval eval)) p.bounds r)
    (hderiv : ∀ p ∈ samples, ∀ h ∈ p.hops,
      hx h ∈ Set.Icc (dy h.xL : ℝ) (dy h.xU : ℝ) ∧
      hy h ∈ Set.Icc (dy h.yL : ℝ) (dy h.yU : ℝ)) :
    ∃ p ∈ samples, ∃ h ∈ p.hops,
      z ∈ Set.Icc (eval h.lm h.rm h.first) (eval h.lm h.rm h.stop) ∧
      ∃ i : ℕ, ∃ hi : i < h.masks.length,
        r * (hy h / hx h) ∈ Set.Icc (rho ^ (4*(h.a+i))) (rho ^ (4*(h.a+i+1))) ∧
        ∀ j : ℕ, h.first ≤ j → j < h.stop →
          (h.masks.get ⟨i, hi⟩).testBit j = true := by
  obtain ⟨p, hp, hc, hrp⟩ := pieces_cover_ratio hr
  obtain ⟨h, hh, hz'⟩ := p.selected_donor hc hrp eval hz (hm p hp)
  obtain ⟨hxl, hyl⟩ := hderiv p hp h hh
  exact ⟨p, hp, h, hh, hz', p.selected_ratio_and_bits hc hh hrp hxl hyl⟩

#print axioms sample0_ok
#print axioms sample_conditional
#print axioms cut_shift_reject

end Berstein.AdaptiveQuarter
