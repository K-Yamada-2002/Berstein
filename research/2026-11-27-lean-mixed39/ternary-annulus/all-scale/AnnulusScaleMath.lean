import AnnulusFormulaLink
import TernaryAnnulusAtlasLabels
import AnnulusExactCuts

namespace Berstein.TernaryAnnulus.Bands

open HallRay.ContinuedFraction Berstein.GuardTree
set_option maxHeartbeats 0

noncomputable def cfCoef := coefficient (coefficientInput chosenTail)
noncomputable def disp (i : Nat) (t : ℝ) := cfCoef (3*i+1) / (1+t*cfCoef (3*i+2))
noncomputable def denV (row arm : Nat) (t : ℝ) :=
  (denAt row arm .time).value cfCoef t

theorem boundedScale {t : ℝ} (h : t ∈ Set.Icc (0 : ℝ) 1) : unitBox.mem t := by
  simpa [unitBox,QBounds.mem] using h

theorem scale_mem (n : Nat) : rho^n ∈ Set.Icc (0 : ℝ) 1 :=
  ⟨(pow_pos rho_pos _).le, pow_le_one₀ rho_pos.le rho_lt_one.le⟩

theorem denV_eq (row arm : Nat) (t : ℝ) :
    denV row arm t = cfCoef (3*(4*row+arm)+3)*(1+t*cfCoef (3*(4*row+arm)+2)) := by
  have e1 : 3+12*row+3*arm = 3*(4*row+arm)+3 := by omega
  have e2 : 2+12*row+3*arm = 3*(4*row+arm)+2 := by omega
  simp only [denV,denAt,ScaleExpr.value,e1,e2,Rat.cast_one]
  ring

theorem denV_linear (row arm : Nat) (t : ℝ) :
    denV row arm t = (1-t)*denV row arm 0+t*denV row arm 1 := by
  simp only [denV_eq]
  ring

def binAt (row : Nat) : Int := binIndices[row]?.getD 0

theorem zipBin (row : Nat) (hr : row < 19) : (binAt row,row) ∈ binIndices.zipIdx := by
  interval_cases row <;> decide +kernel

theorem memBins {row : Nat} (hr : row < 19) (side : ℚ)
    (hs : side = 0 ∨ side = 1) {e : ScaleExpr}
    (he : e ∈ endpointChecks row (binAt row) side) : e ∈ binChecks := by
  unfold binChecks
  refine List.mem_flatMap.mpr ⟨(binAt row,row),zipBin row hr,?_⟩
  rcases hs with rfl | rfl
  · exact List.mem_append.mpr (Or.inl he)
  · exact List.mem_append.mpr (Or.inr he)

theorem endpoint_ratios (row : Nat) (hr : row < 19)
    (side : ℚ) (hs : side = 0 ∨ side = 1) :
    0 < denV row 0 side ∧ 0 < denV row 2 side ∧
    (denV row 0 side / denV row 2 side)^2 ∈
      Set.Icc (powerBin (binAt row) : ℝ) (powerBin (binAt row+1) : ℝ) := by
  have H {e : ScaleExpr} (he : e ∈ endpointChecks row (binAt row) side) :=
    seed_bin_check (boundedScale (show (0 : ℝ) ∈ Set.Icc 0 1 by norm_num))
      (memBins hr side hs he)
  have a := H (e := denAt row 0 (.rat side)) (by simp [endpointChecks])
  have b := H (e := denAt row 2 (.rat side)) (by simp [endpointChecks])
  have c := H (e := .sub (ratioSquared row (.rat side)) (.rat (powerBin (binAt row))))
    (by simp [endpointChecks])
  have d := H (e := .sub (.rat (powerBin (binAt row+1))) (ratioSquared row (.rat side)))
    (by simp [endpointChecks])
  change 0 < denV row 0 side at a
  change 0 < denV row 2 side at b
  change 0 < (denV row 0 side / denV row 2 side) *
    (denV row 0 side / denV row 2 side) - (powerBin (binAt row) : ℝ) at c
  change 0 < (powerBin (binAt row+1) : ℝ) -
    (denV row 0 side / denV row 2 side) * (denV row 0 side / denV row 2 side) at d
  exact ⟨a,b,by rw [Set.mem_Icc,pow_two]; exact ⟨(sub_pos.mp c).le,(sub_pos.mp d).le⟩⟩

theorem exact_ratio_all_scales (row : Nat) (hr : row < 19)
    (t : ℝ) (ht : t ∈ Set.Icc 0 1) :
    (denV row 0 t / denV row 2 t)^2 ∈
      Set.Icc (AnnulusAddresses.seedCut (binAt row) : ℝ)
        (AnnulusAddresses.seedCut (binAt row+1) : ℝ) := by
  obtain ⟨a,b,c⟩ := endpoint_ratios row hr 0 (Or.inl rfl)
  obtain ⟨d,e,f⟩ := endpoint_ratios row hr 1 (Or.inr rfl)
  push_cast at a b c d e f
  rw [denV_linear row 0 t,denV_linear row 2 t]
  exact sq_ratio_between_endpoints _ _ _ _ _ _ _ ht a d b e c f

#print axioms exact_ratio_all_scales
end Berstein.TernaryAnnulus.Bands
