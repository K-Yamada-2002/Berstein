import PerronArithmetic
import GuardSpliceRealization20
import Mathlib.NumberTheory.DiophantineApproximation.Basic

/-! At heights > 2, the usual rational-approximation definition of the
Lagrange spectrum follows from the Perron limsup of the same digit stream.
The only external number-theoretic input is Mathlib's Legendre theorem. -/
namespace Berstein.Perron
open HallRay.ContinuedFraction Berstein.Splice20 Filter

theorem value_floor (h : ℕ) (s : ℕ → PartialQuotient) :
    ⌊value (h : ℝ) s⌋ = (h : ℤ) := by
  rw [value_eq_head_add]
  apply Int.floor_eq_iff.mpr
  push_cast
  exact ⟨by linarith [frac_value_pos s], by linarith [frac_value_lt_one s]⟩

theorem inv_fract (h : ℕ) (s : ℕ → PartialQuotient) :
    (Int.fract (value (h : ℝ) s))⁻¹ =
      value ((s 0).val : ℝ) (fun k => s (k+1)) := by
  have hx : Int.fract (value (h : ℝ) s) = value 0 s := by
    rw [Int.fract, value_floor, value_eq_head_add]
    push_cast
    ring
  rw [hx, value_eq_head_add ((s 0).val : ℝ)]
  conv_lhs => rw [value_zero_eq_tailMap_prefix s 1]
  simp [tailMap, Nat.add_comm, one_div]

theorem cast_real_convergent (h : ℕ) (s : ℕ → PartialQuotient) (n : ℕ) :
    (Real.convergent (value (h : ℝ) s) n : ℝ) = finiteValue (h : ℝ) (pref s n) := by
  induction n generalizing h s with
  | zero => simp [Real.convergent_zero, value_floor, finiteValue, finiteTail, pref]
  | succ n ih =>
      rw [Real.convergent_succ, inv_fract, Rat.cast_add, Rat.cast_inv, ih, value_floor]
      push_cast
      simp [finiteValue, finiteTail, pref, List.range_succ_eq_map, List.map_map,
        Function.comp_def, one_div]

theorem real_convergent_eq (s : ℕ → PartialQuotient) (n : ℕ) :
    Real.convergent (value 0 s) n = rationalConv s n := by
  have E := cast_real_convergent 0 s n
  exact_mod_cast (show (Real.convergent (value 0 s) n : ℝ) =
      (rationalConv s n : ℝ) by
    simpa [finiteValue, finiteTail, rationalConv, cast_wordRat] using E)

theorem conv_den_ge (s : ℕ → PartialQuotient) (n : ℕ) :
    Nat.fib (n + 1) ≤ (rationalConv s n).den := by
  simpa [rationalConv, pref] using (Berstein.continuants_ge_fibonacci (pref s n)).2

theorem conv_den_mono (s : ℕ → PartialQuotient) : Monotone (fun n => (rationalConv s n).den) := by
  apply monotone_nat_of_le_succ
  intro n
  simp only [rationalConv, wordRat_den]
  rw [show pref s (n+1) = pref s n ++ [s n] by simp [pref, List.range_succ],
    coeffs_snoc]
  change (mobiusCoeffs (pref s n)).C ≤
    (mobiusCoeffs (pref s n)).C * (s n).val + (mobiusCoeffs (pref s n)).D
  have h := Nat.mul_le_mul_left (mobiusCoeffs (pref s n)).C (s n).property
  omega

/-- Strictly better than 1/(c q²) with arbitrarily large *reduced* denominators. -/
def UnboundedApprox (x c : ℝ) : Prop :=
  ∀ N : ℕ, ∃ a : ℚ, N ≤ a.den ∧ |x - (a : ℝ)| < 1 / (c * (a.den : ℝ)^2)

/-- The classical spectrum, as a supremum of approximation thresholds. -/
def classicalSpectrum : Set ℝ :=
  {t | ∃ x : ℝ, Irrational x ∧ IsLUB {c | 0 < c ∧ UnboundedApprox x c} t}

theorem approx_iff_height_gt (s : ℕ → PartialQuotient) (n : ℕ) {c : ℝ} (hc : 0 < c) :
    |value 0 s - (rationalConv s n : ℝ)| <
      1 / (c * ((rationalConv s n).den : ℝ)^2) ↔ c < oneSidedHeight s n := by
  let d : ℝ := (rationalConv s n).den
  have hd : 0 < d := by dsimp [d]; exact_mod_cast (rationalConv s n).pos
  have hh : 0 < oneSidedHeight s n := zero_lt_one.trans_le (height_bounds s n).1
  have he : d^2 * |value 0 s - (rationalConv s n : ℝ)| =
      1 / oneSidedHeight s n := normalized_error s n
  have hd2 : 0 < d^2 := sq_pos_of_pos hd
  change |value 0 s - (rationalConv s n : ℝ)| < 1 / (c*d^2) ↔ _
  rw [← mul_lt_mul_iff_right₀ hd2]
  rw [show d^2 * (1 / (c * d^2)) = 1 / c by field_simp [hc.ne', hd.ne'], he]
  simpa only [one_mul] using (div_lt_div_iff₀ hh hc (a := (1 : ℝ)) (c := 1))

theorem perron_classical (s : ℕ → PartialQuotient) (N : ℕ)
    (hs : ∀ n, (s n).val ≤ N)
    (t : ℝ) (ht : 2 < t) (hv : limsup (oneSidedHeight s) atTop = t) :
    t ∈ classicalSpectrum := by
  have up : IsBoundedUnder (· ≤ ·) atTop (oneSidedHeight s) :=
    ⟨(N : ℝ)+2, by
      rw [Filter.eventually_map]
      apply Filter.Eventually.of_forall
      intro n
      have hh : ((s n).val : ℝ) ≤ (N : ℝ) := by exact_mod_cast hs n
      exact (height_bounds s n).2.trans (by linarith)⟩
  have low : IsCoboundedUnder (· ≤ ·) atTop (oneSidedHeight s) :=
    IsCoboundedUnder.of_frequently_ge <|
      (Filter.Eventually.of_forall fun n => (height_bounds s n).1).frequently
  have lower {c : ℝ} (hc : 0 < c) (hct : c < t) : UnboundedApprox (value 0 s) c := by
    intro N
    have hf : ∃ᶠ n in atTop, c < oneSidedHeight s n :=
      frequently_lt_of_lt_limsup low (by rwa [hv])
    obtain ⟨n, hn⟩ := (hf.and_eventually (eventually_ge_atTop (max N 5))).exists
    refine ⟨rationalConv s n, ?_, (approx_iff_height_gt s n hc).2 hn.1⟩
    have hN : N ≤ n := le_trans (le_max_left _ _) hn.2
    have h5 : 5 ≤ n := le_trans (le_max_right _ _) hn.2
    exact hN.trans ((Nat.le_succ _).trans ((Nat.le_fib_self (by omega)).trans (conv_den_ge s n)))
  have hirr : Irrational (value 0 s) := by
    apply (Real.infinite_rat_abs_sub_lt_one_div_den_sq_iff_irrational _).1
    intro fin
    obtain ⟨B, hB⟩ := (fin.image Rat.den).bddAbove
    obtain ⟨a, ha, hgood⟩ := lower one_pos (by linarith) (B+1)
    have le : a.den ≤ B := hB ⟨a, by simpa using hgood, rfl⟩
    omega
  refine ⟨value 0 s, hirr, ?_, ?_⟩
  · intro c hc
    obtain ⟨c0, happ⟩ := hc
    by_contra h
    have htc : t < c := lt_of_not_ge h
    have h2 : (2 : ℝ) < c := ht.trans htc
    have ev : ∀ᶠ n in atTop, oneSidedHeight s n < c :=
      eventually_lt_of_limsup_lt (by rwa [hv]) up
    obtain ⟨K, hK⟩ := Filter.eventually_atTop.1 ev
    obtain ⟨a, hden, ha⟩ := happ ((rationalConv s K).den+1)
    have hd : (0 : ℝ) < a.den := by exact_mod_cast a.pos
    have hag : |value 0 s - (a : ℝ)| < 1 / (2 * (a.den : ℝ)^2) :=
      ha.trans ((one_div_lt_one_div (by positivity : 0 < c * (a.den : ℝ)^2)
        (by positivity : 0 < (2 : ℝ) * (a.den : ℝ)^2)).2
          (mul_lt_mul_of_pos_right h2 (sq_pos_of_pos hd)))
    obtain ⟨n, hn⟩ := Real.exists_rat_eq_convergent hag
    have E : a = rationalConv s n := hn.trans (real_convergent_eq s n)
    rw [E] at hden ha
    have Kn : K ≤ n := by
      by_contra hkn
      have hc : (rationalConv s n).den ≤ (rationalConv s K).den :=
        conv_den_mono s (by omega : n ≤ K)
      omega
    exact (lt_asymm (hK n Kn)) ((approx_iff_height_gt s n c0).1 ha)
  · intro b hub
    by_contra h
    let c := (max b 0 + t) / 2
    have hb : b < t := lt_of_not_ge h
    have hmid₀ : b < c := by
      dsimp [c]
      linarith [le_max_left b (0:ℝ)]
    have hpos : 0 < c := by
      dsimp [c]
      linarith [le_max_right b (0:ℝ)]
    have hmid₁ : c < t := by
      dsimp [c]
      have h' : max b 0 < t := max_lt_iff.mpr ⟨hb, by linarith⟩
      linarith
    exact hmid₀.not_ge (hub ⟨hpos, lower hpos hmid₁⟩)

theorem perron_gt_two_subset_classical {t : ℝ} (ht : 2 < t)
    (h : t ∈ ternaryPerronSpectrum) : t ∈ classicalSpectrum := by
  obtain ⟨s, hs, hv⟩ := h
  exact perron_classical s 3 hs t ht hv

#print axioms real_convergent_eq
#print axioms perron_classical
#print axioms perron_gt_two_subset_classical
end Berstein.Perron
