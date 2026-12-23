import HallRay.ContinuedFraction.Mobius

namespace Berstein.Mixed39
open HallRay.ContinuedFraction

/-- A common bound for both continuant row sums. The bound is independent
of the avoided words, the graph certificate, and the choice of anchors. -/
theorem rowSums_le_pow (w : Word) (h : ∀ d ∈ w, d.val ≤ 3) :
    (mobiusCoeffs w).A + (mobiusCoeffs w).B ≤ 4^w.length ∧
    (mobiusCoeffs w).C + (mobiusCoeffs w).D ≤ 4^w.length := by
  induction w with
  | nil => decide
  | cons d w ih =>
    have ⟨h1,h2⟩ := ih (fun e he => h e (List.mem_cons_of_mem d he))
    have hd := h d (by simp)
    simp only [mobiusCoeffs,List.length_cons,pow_succ]
    constructor
    · exact h2.trans (by omega)
    · have hp := Nat.mul_le_mul hd h2
      rw [show d.val * (mobiusCoeffs w).C + (mobiusCoeffs w).A +
        (d.val * (mobiusCoeffs w).D + (mobiusCoeffs w).B) =
          d.val * ((mobiusCoeffs w).C + (mobiusCoeffs w).D) +
           ((mobiusCoeffs w).A + (mobiusCoeffs w).B) by ring]
      omega

theorem anchoredDenominator_le_pow (w : Word) (h : ∀ d ∈ w, d.val ≤ 3)
    {a : ℝ} (ha : a ≤ 1) :
    ((mobiusCoeffs w).C : ℝ) + (mobiusCoeffs w).D * a ≤ 4^w.length := by
  have h' : ((mobiusCoeffs w).C : ℝ) + (mobiusCoeffs w).D ≤ 4^w.length := by
    exact_mod_cast (rowSums_le_pow w h).2
  have hm := mul_le_mul_of_nonneg_left ha (Nat.cast_nonneg (α := ℝ) (mobiusCoeffs w).D)
  linarith

/-- Any family with unbounded anchored denominators has arbitrarily long
ternary prefixes. This is the step needed to retain the smaller language
when constructing the intersection in the old compact space. -/
theorem lengths_unbounded_of_denominators
    (w : Nat → Word) (a : Nat → ℝ)
    (hd : ∀ k d, d ∈ w k → d.val ≤ 3) (ha : ∀ k, a k ≤ 1)
    (hun : ∀ D : ℝ, ∃ k, D < ((mobiusCoeffs (w k)).C : ℝ) + (mobiusCoeffs (w k)).D * a k) :
    ∀ n, ∃ k, n < (w k).length := by
  intro n
  obtain ⟨k,hk⟩ := hun ((4 : ℝ)^n)
  refine ⟨k,?_⟩
  have hpow := hk.trans_le (anchoredDenominator_le_pow (w k) (hd k) (ha k))
  by_contra hb
  exact (not_lt_of_ge (pow_le_pow_right₀ (by norm_num : (1 : ℝ) ≤ 4) (by omega))) hpow

theorem ratioGrid_extremes :
    (1/25 : ℚ) < (50/51 : ℚ)^140 ∧ (51/50 : ℚ)^141 < 25 := by decide +kernel

end Berstein.Mixed39
#print axioms Berstein.Mixed39.anchoredDenominator_le_pow
#print axioms Berstein.Mixed39.lengths_unbounded_of_denominators
#print axioms Berstein.Mixed39.ratioGrid_extremes
