import RightPeriodNormalization
import TernaryAnnulusGlue

namespace Berstein.RightAnnulus
open Filter Set

theorem scale_range (n : Nat) : (scale mP pP)^(n+1) ∈ Set.Icc 0 (scale mP pP) := by
  have h := period_scale_bounds
  refine ⟨(pow_pos h.1 _).le,?_⟩
  simpa only [pow_one] using pow_le_pow_of_le_one h.1.le h.2.le (show 1 ≤ n+1 by omega)

private theorem upper_limit (α : ℝ) (f : ℝ → ℝ) (h : ContinuousAt f 0) :
    Tendsto (fun n : Nat => α+(scale mP pP)^(n+1)*f ((scale mP pP)^(n+1))) atTop (nhds α) := by
  have b := period_scale_bounds
  have T := tendsto_pow_atTop_nhds_zero_of_lt_one b.1.le b.2
  have shift : Tendsto (fun n : Nat => n+1) atTop atTop := tendsto_add_atTop_nat 1
  have U := T.comp shift
  simpa using (tendsto_const_nhds (x := α)).add (U.mul (h.tendsto.comp U))

/-- Only the positive levels n≥1 occur in the archived right annulus.
The fixed band is kept separate and touched by the first positive level.
Endpoint membership is explicit, not hidden in a rounded finite height. -/
theorem positive_stack_glue {S : Set ℝ} (α finiteLo finiteHi : ℝ) (low high : ℝ → ℝ)
    (finite : Set.Icc finiteLo finiteHi ⊆ S) (hα : α ∈ S)
    (first : α+(scale mP pP)*low (scale mP pP) ≤ finiteHi)
    (hcont : ContinuousAt high 0)
    (covers : ∀ n : Nat, Set.Icc (α+(scale mP pP)^(n+1)*low ((scale mP pP)^(n+1)))
      (α+(scale mP pP)^(n+1)*high ((scale mP pP)^(n+1))) ⊆ S)
    (strictLinks : ∀ t ∈ Set.Icc 0 (scale mP pP),
      (scale mP pP)*low ((scale mP pP)*t) ≤ high t) :
    Set.Icc finiteLo α ⊆ S := by
  let r := scale mP pP
  let lo := fun n : Nat => α+r^(n+1)*low (r^(n+1))
  let hi := fun n : Nat => α+r^(n+1)*high (r^(n+1))
  have link (n : Nat) : lo (n+1) ≤ hi n := by
    have T := strictLinks (r^(n+1)) (scale_range n)
    have Z : 0 ≤ r^(n+1) := (scale_range n).1
    dsimp only [lo,hi]
    rw [pow_succ' r (n+1)]
    simpa [mul_assoc,mul_left_comm r (r^(n+1))] using
      add_le_add_left (mul_le_mul_of_nonneg_left T Z) α
  have full := Berstein.TernaryAnnulus.below_glue hα covers link (upper_limit α high hcont)
  intro x hx
  by_cases e : x ≤ finiteHi
  · exact finite ⟨hx.1,e⟩
  · have l : lo 0 ≤ x := by
      have g : lo 0 ≤ finiteHi := by simpa [lo,r] using first
      exact g.trans (le_of_lt (lt_of_not_ge e))
    exact full ⟨l,hx.2⟩

#print axioms positive_stack_glue
end Berstein.RightAnnulus
