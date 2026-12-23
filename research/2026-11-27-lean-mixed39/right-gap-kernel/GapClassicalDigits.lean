import PerronClassical
import Mathlib.Data.Nat.Fib.Basic

namespace Berstein.GapClassicalDigits
open HallRay.ContinuedFraction Perron Splice20

theorem fract_irrational {x : ℝ} (hx : Irrational x) : Irrational (Int.fract x) :=
  irrational_sub_intCast_iff.mpr hx

theorem fract_pos {x : ℝ} (hx : Irrational x) : 0 < Int.fract x :=
  lt_of_le_of_ne (Int.fract_nonneg x) (fract_irrational hx).ne_zero.symm

noncomputable def iter (x : ℝ) : ℕ → ℝ
  | 0 => Int.fract x
  | n+1 => Int.fract (iter x n)⁻¹

theorem iter_irrational {x : ℝ} (hx : Irrational x) (n : ℕ) : Irrational (iter x n) := by
  induction n with
  | zero => exact fract_irrational hx
  | succ n ih => exact fract_irrational ih.inv

theorem iter_mem {x : ℝ} (hx : Irrational x) (n : ℕ) : iter x n ∈ Set.Ioo 0 1 := by
  cases n with
  | zero => exact ⟨fract_pos hx, Int.fract_lt_one _⟩
  | succ n => exact ⟨fract_pos (iter_irrational hx n).inv, Int.fract_lt_one _⟩

theorem floor_inv_pos {y : ℝ} (hy : y ∈ Set.Ioo 0 1) : 0 < ⌊y⁻¹⌋ := by
  have H : (1 : ℝ) ≤ y⁻¹ := by
    rw [← one_div]
    exact (le_div_iff₀ hy.1).2 (by linarith [hy.2])
  have hh : (1:ℤ) ≤ ⌊y⁻¹⌋ := Int.le_floor.mpr (by exact_mod_cast H)
  omega

noncomputable def digits (x : ℝ) (hx : Irrational x) (n : ℕ) : PartialQuotient :=
  ⟨(⌊(iter x n)⁻¹⌋ : ℤ).toNat, by have := floor_inv_pos (iter_mem hx n); omega⟩

theorem digit_relation (x : ℝ) (hx : Irrational x) (n : ℕ) :
    iter x n = 1 / ((digits x hx n).val + iter x (n+1)) := by
  have hp := (floor_inv_pos (iter_mem hx n)).le
  have hh : ((digits x hx n).val : ℝ) = ((⌊(iter x n)⁻¹⌋ : ℤ) : ℝ) := by
    exact_mod_cast Int.toNat_of_nonneg hp
  rw [hh]
  simp only [iter, Int.fract]
  rw [show ((⌊(iter x n)⁻¹⌋ : ℤ) : ℝ) + ((iter x n)⁻¹ - ⌊(iter x n)⁻¹⌋) =
    (iter x n)⁻¹ by ring, one_div, inv_inv]

theorem nest (x : ℝ) (hx : Irrational x) (a n : ℕ) :
    tailMap ((List.range n).map (fun j => digits x hx (a+j))) (iter x (a+n)) = iter x a := by
  induction n generalizing a with
  | zero => simp
  | succ n ih =>
    rw [List.range_succ_eq_map, List.map_cons, tailMap_cons, List.map_map]
    simp only [Function.comp_def, Nat.add_zero]
    have h : (List.range n).map (fun j => digits x hx (a + (j+1))) =
        (List.range n).map (fun j => digits x hx (a+1+j)) := by
      apply List.map_congr_left
      intro j hj
      congr 1
      omega
    rw [h, show a+(n+1)=a+1+n by omega, ih]
    exact (digit_relation x hx a).symm

theorem value_digits (x : ℝ) (hx : Irrational x) : value 0 (digits x hx) = Int.fract x := by
  by_contra H
  have hε : 0 < |value 0 (digits x hx) - Int.fract x| :=
    abs_pos.mpr (sub_ne_zero.mpr H)
  obtain ⟨N, _, hN⟩ := radius_error_small _ hε
  have hn := nest x hx 0 N
  simp only [Nat.zero_add] at hn
  have hb := abs_value_zero_sub_tailMap_prefix_le (digits x hx) N
    (t := iter x N) ⟨(iter_mem hx N).1.le, (iter_mem hx N).2.le⟩
  change tailMap ((List.range N).map (digits x hx)) (iter x N) = Int.fract x at hn
  rw [hn] at hb
  have hp : (0 : ℝ) ≤ 1 / 4^(N/2) := by positivity
  rw [show (2 : ℝ) / 4^(N/2) = 2 * (1/4^(N/2)) by ring] at hN
  linarith

/-- Changing the integer part changes neither the approximation errors
nor the reduced denominators. -/
theorem approx_shift (x : ℝ) (m : ℤ) (c : ℝ) :
    UnboundedApprox (x-(m:ℝ)) c ↔ UnboundedApprox x c := by
  constructor
  · intro h n
    obtain ⟨a,ha,he⟩ := h n
    refine ⟨a+(m:ℚ), by simpa using ha, ?_⟩
    simpa only [Rat.add_intCast_den, Rat.cast_add, Rat.cast_intCast,
      sub_sub, add_comm] using he
  · intro h n
    obtain ⟨a,ha,he⟩ := h n
    refine ⟨a-(m:ℚ), by simpa using ha, ?_⟩
    rw [Rat.sub_intCast_den, Rat.cast_sub, Rat.cast_intCast, show x-(m:ℝ)-((a:ℝ)-(m:ℝ))=x-a by ring]
    exact he

theorem stream_of_classical {t : ℝ} (h : t ∈ classicalSpectrum) :
    ∃ s : ℕ → PartialQuotient, IsLUB {c : ℝ | 0 < c ∧ UnboundedApprox (value 0 s) c} t := by
  obtain ⟨x,hx,ht⟩ := h
  refine ⟨digits x hx, ?_⟩
  rw [value_digits]
  have H : {c : ℝ | 0 < c ∧ UnboundedApprox (Int.fract x) c} =
      {c : ℝ | 0 < c ∧ UnboundedApprox x c} := by
    ext c
    simp only [Set.mem_setOf_eq, Int.fract, approx_shift]
  rwa [H]

#print axioms stream_of_classical
end Berstein.GapClassicalDigits

namespace Berstein.GapClassicalDigits
open HallRay.ContinuedFraction Perron Splice20

theorem above_digit (s : ℕ → PartialQuotient) (n : ℕ) :
    ((s n).val : ℝ) ≤ oneSidedHeight s n := by
  have hb := (tailMap_mem_Icc ((List.range n).map (backward s n))
    (by norm_num : (0:ℝ) ∈ Set.Icc 0 1)).1
  have hf := (value_zero_mem_Icc (forward s n)).1
  unfold oneSidedHeight exposedFold
  linarith

theorem eventually_upper {s : ℕ → PartialQuotient} {t y : ℝ}
    (ht : IsLUB {c : ℝ | 0 < c ∧ UnboundedApprox (value 0 s) c} t)
    (hy : t < y) (hy0 : 0 < y) : ∃ N, ∀ n ≥ N, oneSidedHeight s n ≤ y := by
  by_contra! h
  have ha : UnboundedApprox (value 0 s) y := by
    intro N
    obtain ⟨n, hn, hn'⟩ := h (max 5 N)
    have hn5 : 5 ≤ n := (le_max_left _ _).trans hn
    have hN : N ≤ n := (le_max_right _ _).trans hn
    exact ⟨rationalConv s n, hN.trans ((Nat.le_succ _).trans
      ((Nat.le_fib_self (by omega)).trans (conv_den_ge s n))),
      (approx_iff_height_gt s n hy0).2 hn'⟩
  exact hy.not_ge (ht.1 ⟨hy0,ha⟩)

theorem arbitrarily_high {s : ℕ → PartialQuotient} {t y : ℝ}
    (ht : IsLUB {c : ℝ | 0 < c ∧ UnboundedApprox (value 0 s) c} t)
    (hy : y < t) (hy2 : 2 < y) (N : ℕ) : ∃ n ≥ N, y < oneSidedHeight s n := by
  obtain ⟨c, hc, hyc, _⟩ := ht.exists_between hy
  obtain ⟨a, ha, he⟩ := hc.2 ((rationalConv s N).den+1)
  have hc0 : 0 < c := hc.1
  have hd : (0 : ℝ) < a.den := by exact_mod_cast a.pos
  have hgood : |value 0 s - (a : ℝ)| < 1 / (2 * (a.den : ℝ)^2) :=
    he.trans ((one_div_lt_one_div (by positivity : 0 < c * (a.den : ℝ)^2)
      (by positivity : 0 < (2 : ℝ) * (a.den : ℝ)^2)).2
        (mul_lt_mul_of_pos_right (hy2.trans hyc) (sq_pos_of_pos hd)))
  obtain ⟨n, hn⟩ := Real.exists_rat_eq_convergent hgood
  have hr := hn.trans (real_convergent_eq s n)
  rw [hr] at ha he
  have hnN : N ≤ n := by
    by_contra! hn
    have hh := conv_den_mono s hn.le
    change (rationalConv s n).den ≤ (rationalConv s N).den at hh
    omega
  exact ⟨n, hnN, hyc.trans ((approx_iff_height_gt s n hc.1).1 he)⟩

#print axioms eventually_upper
#print axioms arbitrarily_high
end Berstein.GapClassicalDigits
