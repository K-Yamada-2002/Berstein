import GuardSplice20
import Berstein.CylinderBound
import Mathlib.Data.Rat.Cast.CharZero

/-! Exact normalized errors of the convergents of the same stream used by
the released successor-to-Perron theorem. No change to upstream definitions. -/
namespace Berstein.Perron
open HallRay.ContinuedFraction Berstein.Splice20

theorem coeffs_snoc (w : Word) (p : PartialQuotient) :
    mobiusCoeffs (w ++ [p]) =
      ⟨(mobiusCoeffs w).A * p.val + (mobiusCoeffs w).B, (mobiusCoeffs w).A,
        (mobiusCoeffs w).C * p.val + (mobiusCoeffs w).D, (mobiusCoeffs w).C⟩ := by
  induction w with
  | nil => simp [mobiusCoeffs]
  | cons a w ih =>
      simp only [List.cons_append, mobiusCoeffs, ih]
      congr 1
      ring

theorem coeffs_reverse (w : Word) :
    mobiusCoeffs w.reverse =
      ⟨(mobiusCoeffs w).D, (mobiusCoeffs w).B,
        (mobiusCoeffs w).C, (mobiusCoeffs w).A⟩ := by
  induction w with
  | nil => rfl
  | cons a w ih =>
      simp only [List.reverse_cons, coeffs_snoc, mobiusCoeffs, ih]
      congr 1 <;> ring

theorem coeffs_coprime (w : Word) :
    Nat.Coprime (mobiusCoeffs w).C (mobiusCoeffs w).A := by
  let d := Nat.gcd (mobiusCoeffs w).C (mobiusCoeffs w).A
  have hc : d ∣ (mobiusCoeffs w).C := Nat.gcd_dvd_left _ _
  have ha : d ∣ (mobiusCoeffs w).A := Nat.gcd_dvd_right _ _
  have h₁ : d ∣ (mobiusCoeffs w).A * (mobiusCoeffs w).D := dvd_mul_of_dvd_left ha _
  have h₂ : d ∣ (mobiusCoeffs w).B * (mobiusCoeffs w).C := dvd_mul_of_dvd_right hc _
  rcases abs_eq (show (0 : ℝ) ≤ 1 by norm_num) |>.mp (abs_mobius_det w) with h | h
  · have he : (mobiusCoeffs w).A * (mobiusCoeffs w).D =
        (mobiusCoeffs w).B * (mobiusCoeffs w).C + 1 := by
      exact_mod_cast (show ((mobiusCoeffs w).A : ℝ) * (mobiusCoeffs w).D =
        (mobiusCoeffs w).B * (mobiusCoeffs w).C + 1 by linarith)
    have hd := Nat.dvd_sub h₁ h₂
    rw [show (mobiusCoeffs w).A * (mobiusCoeffs w).D -
      (mobiusCoeffs w).B * (mobiusCoeffs w).C = 1 by omega] at hd
    exact Nat.dvd_one.mp hd
  · have he : (mobiusCoeffs w).B * (mobiusCoeffs w).C =
        (mobiusCoeffs w).A * (mobiusCoeffs w).D + 1 := by
      exact_mod_cast (show ((mobiusCoeffs w).B : ℝ) * (mobiusCoeffs w).C =
        (mobiusCoeffs w).A * (mobiusCoeffs w).D + 1 by linarith)
    have hd := Nat.dvd_sub h₂ h₁
    rw [show (mobiusCoeffs w).B * (mobiusCoeffs w).C -
      (mobiusCoeffs w).A * (mobiusCoeffs w).D = 1 by omega] at hd
    exact Nat.dvd_one.mp hd

def wordRat (w : Word) : ℚ := mkRat (mobiusCoeffs w).A (mobiusCoeffs w).C

@[simp] theorem wordRat_den (w : Word) : (wordRat w).den = (mobiusCoeffs w).C := by
  unfold wordRat
  rw [Rat.den_mkRat]
  simp [Nat.ne_of_gt (mobius_C_pos w), coeffs_coprime w]

theorem cast_wordRat (w : Word) : ((wordRat w : ℚ) : ℝ) = tailMap w 0 := by
  unfold wordRat
  rw [Rat.cast_mkRat_of_ne_zero _ (by exact_mod_cast (mobius_C_pos w).ne'),
    tailMap_eq_mobius _ _ le_rfl]
  push_cast
  simp

def pref (s : ℕ → PartialQuotient) (n : ℕ) : Word := (List.range n).map s

def rationalConv (s : ℕ → PartialQuotient) (n : ℕ) : ℚ := wordRat (pref s n)

theorem frac_value_pos (s : ℕ → PartialQuotient) : 0 < value 0 s := by
  rw [value_zero_eq_tailMap_prefix s 1]
  simp only [List.range_succ, List.range_zero, List.nil_append, List.map_singleton,
    tailMap_cons, tailMap_nil]
  have h := (value_zero_mem_Icc (fun k => s (1 + k))).1
  exact one_div_pos.mpr (lt_of_lt_of_le (by norm_num) (add_le_add (one_le_partialQuotient _) h))

theorem frac_value_lt_one (s : ℕ → PartialQuotient) : value 0 s < 1 := by
  rw [value_zero_eq_tailMap_prefix s 1]
  simp only [List.range_succ, List.range_zero, List.nil_append, List.map_singleton,
    tailMap_cons, tailMap_nil]
  have hp := frac_value_pos (fun k => s (1 + k))
  have hd : 1 < ((s 0).val : ℝ) + value 0 (fun k => s (1 + k)) := by
    linarith [one_le_partialQuotient (s 0)]
  exact (div_lt_one (by linarith)).2 hd

theorem exposed_reverse (s : ℕ → PartialQuotient) (n : ℕ) :
    exposedFold (backward s n) n 0 = denominatorRatio (pref s n) := by
  unfold exposedFold denominatorRatio
  rw [reverse_backward, show (List.range n).map s = pref s n by rfl,
    tailMap_eq_mobius _ _ le_rfl, coeffs_reverse]
  simp

/-- In Perron's identity the denominator is the reduced denominator. -/
theorem normalized_error (s : ℕ → PartialQuotient) (n : ℕ) :
    ((rationalConv s n).den : ℝ)^2 *
        |value 0 s - (rationalConv s n : ℝ)| =
      1 / oneSidedHeight s n := by
  let w := pref s n
  let b := value 0 (fun k => s (n+k))
  have hb : 0 < b := frac_value_pos _
  have hn : value 0 s = tailMap w b := value_zero_eq_tailMap_prefix s n
  have ht : b = 1 / ((s n).val + value 0 (forward s n)) := by
    dsimp only [b]
    rw [value_zero_eq_tailMap_prefix (fun k => s (n+k)) 1]
    simp only [List.range_succ, List.range_zero, List.nil_append, List.map_singleton,
      tailMap_cons, tailMap_nil, Nat.add_zero]
    have he : (fun k => s (n + (1 + k))) = forward s n := by
      funext k
      unfold forward
      congr 1
      omega
    rw [he]
  have hS : 0 < ((s n).val : ℝ) + value 0 (forward s n) :=
    lt_of_lt_of_le (by norm_num)
      (add_le_add (one_le_partialQuotient _) (value_zero_mem_Icc _).1)
  unfold rationalConv
  change ((wordRat w).den : ℝ)^2 * |value 0 s - (wordRat w : ℝ)| = _
  rw [hn, cast_wordRat, wordRat_den, abs_tailMap_sub_exact w _ _ hb.le le_rfl,
    sub_zero, abs_of_pos hb, mul_zero, add_zero, oneSidedHeight, exposed_reverse]
  unfold denominatorRatio
  change _ = 1 / ((s n).val + ((mobiusCoeffs w).D : ℝ) / (mobiusCoeffs w).C +
    value 0 (forward s n))
  rw [ht]
  have hq : (0 : ℝ) < (mobiusCoeffs w).C := by exact_mod_cast mobius_C_pos w
  let q : ℝ := (mobiusCoeffs w).C
  let d : ℝ := (mobiusCoeffs w).D
  let X : ℝ := (s n).val + value 0 (forward s n)
  have hX : 0 < X := hS
  have hQ : 0 < q := hq
  have h0 : 0 < q * X + d := by
    have hd : 0 ≤ d := by dsimp [d]; positivity
    exact add_pos_of_pos_of_nonneg (mul_pos hQ hX) hd
  rw [show (s n).val + d / q + value 0 (forward s n) = X + d / q by
    dsimp only [X]; ring]
  change q^2 * ((1 / X) / ((q + d * (1 / X)) * q)) = 1 / (X + d / q)
  have e1 : q + d * (1 / X) = (q * X + d) / X := by
    apply (eq_div_iff hX.ne').2
    rw [add_mul, mul_assoc, one_div, inv_mul_cancel₀ hX.ne', mul_one]
  have e2 : X + d / q = (q * X + d) / q := by
    apply (eq_div_iff hQ.ne').2
    rw [add_mul, div_mul_cancel₀ _ hQ.ne', mul_comm X q]
  rw [e1, e2]
  field_simp [hQ.ne', hX.ne', h0.ne']

/-- Bounds used for the limsup can be taken directly from any finite alphabet. -/
theorem height_bounds (s : ℕ → PartialQuotient) (n : ℕ) :
    1 ≤ oneSidedHeight s n ∧ oneSidedHeight s n ≤ (s n).val + 2 := by
  have left := tailMap_mem_Icc (pref (backward s n) n) (by norm_num : (0 : ℝ) ∈ Set.Icc 0 1)
  have right := value_zero_mem_Icc (forward s n)
  have head := one_le_partialQuotient (s n)
  change 1 ≤ (s n).val + tailMap (pref (backward s n) n) 0 + value 0 (forward s n) ∧
    (s n).val + tailMap (pref (backward s n) n) 0 + value 0 (forward s n) ≤ _
  exact ⟨by linarith [left.1,right.1], by linarith [left.2,right.2]⟩

#print axioms coeffs_coprime
#print axioms normalized_error
end Berstein.Perron
