import PerronClassical

namespace Berstein.Perron
open Set

/-- At every positive approximation threshold, infinitely many distinct
reduced rationals is equivalent to arbitrarily large reduced denominators. -/
theorem unbounded_iff_infinite (x c : ℝ) (hc : 0 < c) :
    UnboundedApprox x c ↔
      {a : ℚ | |x - (a : ℝ)| < 1 / (c * (a.den : ℝ)^2)}.Infinite := by
  let A := {a : ℚ | |x - (a : ℝ)| < 1 / (c * (a.den : ℝ)^2)}
  constructor
  · intro h fin
    obtain ⟨K, hK⟩ := (fin.image Rat.den).bddAbove
    obtain ⟨a, ha, hg⟩ := h (K+1)
    have hk : a.den ≤ K := hK ⟨a,hg,rfl⟩
    omega
  · intro h K
    by_contra! no
    have dx : 0 ≤ |x| + 1 / c := by positivity
    obtain ⟨J, hJ⟩ := exists_nat_gt ((K : ℝ) * (|x| + 1/c))
    let f : ℚ → ℤ × ℕ := fun q => (q.num,q.den)
    have inj : Function.Injective f := by
      intro a b hab
      simp only [f,Prod.mk_inj] at hab
      rw [← Rat.num_div_den a, ← Rat.num_div_den b, hab.1,hab.2]
    have sub : f '' A ⊆ Icc (-(J : ℤ)) (J : ℤ) ×ˢ Iic K := by
      rintro _ ⟨a,ha,rfl⟩
      have hgood : |x - (a : ℝ)| < 1 / (c * (a.den : ℝ)^2) := ha
      have hden : a.den ≤ K := by
        by_contra! hn
        exact (not_lt_of_ge (no a hn.le)) hgood
      have hd : (0 : ℝ) < a.den := by exact_mod_cast a.pos
      have hd1 : (1 : ℝ) ≤ a.den := by exact_mod_cast a.pos
      have ht : 1 / (c * (a.den : ℝ)^2) ≤ 1 / c := by
        apply (div_le_div_iff₀ (by positivity) hc).2
        nlinarith [mul_le_mul_of_nonneg_left (show (1 : ℝ) ≤ (a.den : ℝ)^2 by nlinarith) hc.le]
      have hu : |(a : ℝ)| ≤ |x| + 1/c := by
        have hh := abs_sub_abs_le_abs_sub (a : ℝ) x
        rw [abs_sub_comm (a : ℝ) x] at hh
        linarith [hgood.trans_le ht]
      have hn0 : |((a.num : ℤ) : ℝ)| = |(a : ℝ)| * a.den := by
        rw [Rat.cast_def, abs_div, abs_of_pos hd, div_mul_cancel₀ _ hd.ne']
      have numle : |(a.num : ℝ)| ≤ (J : ℝ) := by
        rw [hn0]
        have hden' : (a.den : ℝ) ≤ K := by exact_mod_cast hden
        calc
          _ ≤ (|x| + 1 / c) * (a.den : ℝ) := mul_le_mul_of_nonneg_right hu hd.le
          _ ≤ (|x| + 1 / c) * (K : ℝ) := mul_le_mul_of_nonneg_left hden' dx
          _ ≤ (J : ℝ) := by simpa only [mul_comm] using hJ.le
      have ni : |a.num| ≤ (J : ℤ) := by exact_mod_cast numle
      exact ⟨abs_le.mp ni,hden⟩
    exact h ((Finite.subset ((finite_Icc _ _).prod (finite_Iic _)) sub).of_finite_image inj.injOn)

/-- This is the equivalent usual definition phrased with infinitely
many rational approximants rather than unbounded denominators. -/
theorem classicalSpectrum_eq_infinitely_many :
    classicalSpectrum = {t | ∃ x : ℝ, Irrational x ∧ IsLUB {c | 0 < c ∧
      {a : ℚ | |x - (a : ℝ)| < 1 / (c * (a.den : ℝ)^2)}.Infinite} t} := by
  ext t
  change (∃ x : ℝ, Irrational x ∧ IsLUB {c | 0 < c ∧ UnboundedApprox x c} t) ↔ _
  suffices ∀ x : ℝ, {c | 0 < c ∧ UnboundedApprox x c} =
      {c | 0 < c ∧ {a : ℚ | |x - (a : ℝ)| < 1 / (c * (a.den : ℝ)^2)}.Infinite} by
    simp only [mem_setOf_eq,this]
  intro x
  ext c
  simp only [mem_setOf_eq]
  constructor
  · intro H
    exact ⟨H.1,(unbounded_iff_infinite x c H.1).1 H.2⟩
  · intro H
    exact ⟨H.1,(unbounded_iff_infinite x c H.1).2 H.2⟩

#print axioms unbounded_iff_infinite
#print axioms classicalSpectrum_eq_infinitely_many
end Berstein.Perron
