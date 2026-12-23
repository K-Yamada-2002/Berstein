import TernaryAnnulusBands

namespace Berstein.TernaryAnnulus.Bands
open ScaleExpr

def denAt (row arm : Nat) (t : ScaleExpr) : ScaleExpr :=
  .mul (.coeff (3+12*row+3*arm)) (.add (.rat 1) (.mul (.coeff (2+12*row+3*arm)) t))

def ratioAt (row : Nat) (t : ScaleExpr) : ScaleExpr :=
  .div (denAt row 0 t) (denAt row 2 t)

def ratioSquared (row : Nat) (t : ScaleExpr) : ScaleExpr :=
  .mul (ratioAt row t) (ratioAt row t)

def powerBin (b : Int) : ℚ :=
  if b ≥ 0 then (51/50 : ℚ)^b.toNat else (50/51 : ℚ)^(-b).toNat

def binIndices : List Int := [-16,15,-53,13,13,15,15,-120,-120,15,15,15,15,-92,-92,-52,15,120,-14]
def endpointChecks (row : Nat) (b : Int) (side : ℚ) : List ScaleExpr :=
  let T := .rat side
  [denAt row 0 T, denAt row 2 T,
    .sub (ratioSquared row T) (.rat (powerBin b)),
    .sub (.rat (powerBin (b+1))) (ratioSquared row T)]

def binChecks : List ScaleExpr :=
  binIndices.zipIdx.flatMap (fun (b,row) =>
    endpointChecks row b 0 ++ endpointChecks row b 1)

def allEndpointChecks : Bool :=
  binChecks.all (fun e => e.tryPositive boxes unitBox)
theorem allEndpointChecks_true : allEndpointChecks = true := by decide +kernel

theorem checked_bin_comparisons {v : Nat → ℝ} {t : ℝ}
    (h : ∀ i, (boxes i).mem (v i)) (ht : unitBox.mem t) {e : ScaleExpr} (he : e ∈ binChecks) :
    0 < e.value v t :=
  e.tryPositive_sound h ht (List.all_eq_true.mp allEndpointChecks_true e he)

/-- Endpoint squared-ratio constraints suffice for the whole scale interval. -/
theorem sq_ratio_between_endpoints (a₀ a₁ b₀ b₁ t lo hi : ℝ)
    (tb : t ∈ Set.Icc 0 1) (ap₀ : 0 < a₀) (ap₁ : 0 < a₁)
    (bp₀ : 0 < b₀) (bp₁ : 0 < b₁)
    (h₀ : (a₀/b₀)^2 ∈ Set.Icc lo hi) (h₁ : (a₁/b₁)^2 ∈ Set.Icc lo hi) :
    (((1-t)*a₀+t*a₁)/((1-t)*b₀+t*b₁))^2 ∈ Set.Icc lo hi := by
  let x := a₀/b₀
  let y := a₁/b₁
  let z := ((1-t)*a₀+t*a₁)/((1-t)*b₀+t*b₁)
  have xp : 0 < x := div_pos ap₀ bp₀
  have yp : 0 < y := div_pos ap₁ bp₁
  have zm : z ∈ Set.Icc (min x y) (max x y) :=
    ratio_between_endpoints a₀ a₁ b₀ b₁ t _ _ tb bp₀ bp₁
      ⟨min_le_left _ _,le_max_left _ _⟩ ⟨min_le_right _ _,le_max_right _ _⟩
  have mp : 0 < min x y := lt_min xp yp
  have zp : 0 < z := mp.trans_le zm.1
  have zmin : (min x y)^2 ≤ z^2 := by
    have h := mul_nonneg (sub_nonneg.mpr zm.1) (add_nonneg zp.le mp.le)
    nlinarith only [h]
  have zmax : z^2 ≤ (max x y)^2 := by
    have h := mul_nonneg (sub_nonneg.mpr zm.2) (add_nonneg (zp.le.trans zm.2) zp.le)
    nlinarith only [h]
  by_cases hxy : x ≤ y
  · exact ⟨h₀.1.trans (by simpa [min_eq_left hxy] using zmin),
      (by simpa [max_eq_right hxy] using zmax : z^2 ≤ y^2).trans h₁.2⟩
  · have hyx : y ≤ x := (lt_of_not_ge hxy).le
    exact ⟨h₁.1.trans (by simpa [min_eq_right hyx] using zmin),
      (by simpa [max_eq_left hyx] using zmax : z^2 ≤ x^2).trans h₀.2⟩

#print axioms checked_bin_comparisons
#print axioms sq_ratio_between_endpoints
end Berstein.TernaryAnnulus.Bands
