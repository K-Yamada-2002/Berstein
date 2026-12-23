import Berstein.Normalization

namespace Berstein.PrefixPath
open HallRay.ContinuedFraction

/-- The upstream complete-quotient convention has C = q_n and D = q_(n-1). -/
theorem appendCoeffs (w : Word) (a : PartialQuotient) :
    mobiusCoeffs (w ++ [a]) =
      let m := mobiusCoeffs w
      ⟨m.A * a.val + m.B, m.A, m.C * a.val + m.D, m.C⟩ := by
  induction w with
  | nil => simp [mobiusCoeffs]
  | cons h w ih =>
    simp only [List.cons_append, mobiusCoeffs]
    rw [ih]
    congr 1; ring

theorem C_mono {u v : Word} (h : u <+: v) :
    (mobiusCoeffs u).C ≤ (mobiusCoeffs v).C := by
  obtain ⟨s,rfl⟩ := h
  induction s using List.reverseRecOn with
  | nil => simp
  | append_singleton s a ih =>
      rw [← List.append_assoc, appendCoeffs]
      have hp := Nat.succ_le_iff.mpr a.property
      have hm := Nat.mul_le_mul_left (mobiusCoeffs (u++s)).C hp
      simp only [Nat.mul_one] at hm
      dsimp
      omega

theorem sum_append_digit (w : Word) (a : PartialQuotient) :
    (mobiusCoeffs w).C + (mobiusCoeffs w).D + 1 ≤
      (mobiusCoeffs (w ++ [a])).C + (mobiusCoeffs (w ++ [a])).D := by
  have hp := Nat.succ_le_iff.mpr a.property
  have hm := Nat.mul_le_mul_left (mobiusCoeffs w).C hp
  simp only [Nat.mul_one] at hm
  have hC := mobius_C_pos w
  rw [appendCoeffs]
  dsimp
  omega

theorem len_le_sum (w : Word) :
    w.length + 1 ≤ (mobiusCoeffs w).C + (mobiusCoeffs w).D := by
  induction w using List.reverseRecOn with
  | nil => decide
  | append_singleton w a ih =>
      have h := sum_append_digit w a
      simp only [List.length_append, List.length_singleton]
      omega

theorem C_add_one_through_pair (w : Word) (a b : PartialQuotient) :
    (mobiusCoeffs w).C + 1 ≤ (mobiusCoeffs (w ++ [a,b])).C := by
  rw [show [a,b] = [a] ++ [b] by rfl, ← List.append_assoc, appendCoeffs, appendCoeffs]
  dsimp
  have ha := Nat.succ_le_iff.mpr a.property
  have hb := Nat.succ_le_iff.mpr b.property
  have hm := Nat.mul_le_mul_left (mobiusCoeffs w).C ha
  have hm' := Nat.mul_le_mul_left ((mobiusCoeffs w).C * a.val + (mobiusCoeffs w).D) hb
  simp only [Nat.mul_one] at hm hm'
  have hC := mobius_C_pos w
  omega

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

/-- Anchors are fractional tails, so the normalization actually used by
the chart compares the C+D*x denominators, not D+C*x. -/
theorem comparable_C (l r : Word) {a b : ℝ}
    (ha : a ∈ Set.Icc (0 : ℝ) 1) (hb : b ∈ Set.Icc (0 : ℝ) 1)
    (h : Berstein.Normalization.scale r b / Berstein.Normalization.scale l a
      ∈ Set.Icc (1/25 : ℝ) 25) :
    (mobiusCoeffs l).C ≤ 10 * (mobiusCoeffs r).C ∧
    (mobiusCoeffs r).C ≤ 10 * (mobiusCoeffs l).C := by
  let c : ℝ := (mobiusCoeffs l).C
  let d : ℝ := (mobiusCoeffs r).C
  let x : ℝ := c + (mobiusCoeffs l).D*a
  let y : ℝ := d + (mobiusCoeffs r).D*b
  have hc : 0 < c := by dsimp [c]; exact_mod_cast mobius_C_pos l
  have hd : 0 < d := by dsimp [d]; exact_mod_cast mobius_C_pos r
  have hx : c ≤ x := by have := mul_nonneg (show (0 : ℝ) ≤ (mobiusCoeffs l).D by positivity) ha.1; dsimp [x]; linarith
  have hy : d ≤ y := by have := mul_nonneg (show (0 : ℝ) ≤ (mobiusCoeffs r).D by positivity) hb.1; dsimp [y]; linarith
  have Hx : x ≤ 2*c := by
    have hle : ((mobiusCoeffs l).D : ℝ) ≤ c := by dsimp [c]; exact_mod_cast mobius_D_le_C l
    have hm := mul_le_mul_of_nonneg_left ha.2 (show (0 : ℝ) ≤ (mobiusCoeffs l).D by positivity)
    dsimp [x]; linarith
  have Hy : y ≤ 2*d := by
    have hle : ((mobiusCoeffs r).D : ℝ) ≤ d := by dsimp [d]; exact_mod_cast mobius_D_le_C r
    have hm := mul_le_mul_of_nonneg_left hb.2 (show (0 : ℝ) ≤ (mobiusCoeffs r).D by positivity)
    dsimp [y]; linarith
  have hxp := hc.trans_le hx
  have hyp := hd.trans_le hy
  change 1/y^2 / (1/x^2) ∈ Set.Icc (1/25 : ℝ) 25 at h
  have he : 1/y^2 / (1/x^2) = x^2/y^2 := by rw [div_div_eq_mul_div]; ring
  rw [he] at h
  have h₁ := (le_div_iff₀ (sq_pos_of_pos hyp)).mp h.1
  have h₂ := (div_le_iff₀ (sq_pos_of_pos hyp)).mp h.2
  have xy : x ≤ 5*y := by
    by_contra! hn
    have hp := mul_pos (show 0 < x-5*y by linarith) (show 0 < x+5*y by positivity)
    nlinarith
  have yx : y ≤ 5*x := by
    by_contra! hn
    have hp := mul_pos (show 0 < y-5*x by linarith) (show 0 < y+5*x by positivity)
    nlinarith
  constructor
  · have hh : c ≤ 10*d := by linarith
    dsimp [c,d] at hh
    exact_mod_cast hh
  · have hh : d ≤ 10*c := by linarith
    dsimp [c,d] at hh
    exact_mod_cast hh

#print axioms appendCoeffs
#print axioms comparable_C
end Berstein.PrefixPath
