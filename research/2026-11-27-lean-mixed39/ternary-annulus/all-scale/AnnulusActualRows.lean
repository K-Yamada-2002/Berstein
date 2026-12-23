import AnnulusScaleRows

namespace Berstein.TernaryAnnulus.Bands
open HallRay.ContinuedFraction Berstein.GuardTree
open Berstein.GraphCertificate Berstein.SemanticAtlas Berstein.TernaryGraphLift
open Berstein.AnnulusAddresses
set_option maxHeartbeats 0

theorem word_same_on_arm (i j n : Nat) (h : seedArmAt i = seedArmAt j) :
    wordAt i n = wordAt j n := by unfold wordAt seedTailAt; rw [h]

theorem actual_row_at_scale {I : Input} {D : Atlas} {A : ByteArray}
    (G : Good I D Guard.profile)
    (hdim : I.states = 30) (hlab : atlasLabelsOK I D = true)
    (harms : seedArmsCheck I D = true) (had : allAddresses I A = true)
    (r n : Nat) (hr : r < 19) :
    ∃ s : RealRow I G.model A,
      s.left = wordAt (4*r) n ∧ s.right = wordAt (4*r+2) n ∧
      s.target = Set.Icc (pointAt r ((addressAt r).j-1) n) (pointAt r ((addressAt r).j+1) n) ∧
      ∀ k : Nat, joinAt G.model (addressAt r).left (addressAt r).right s.left s.right
        (((k : ℚ)/32 : ℚ) : ℝ) = pointAt r k n := by
  let z := addressAt r
  let u := wordAt (4*r) n
  let v := wordAt (4*r+2) n
  have al := table_alignment r hr
  have h := List.all_eq_true.mp had z al.1
  have ul : G.model.ok z.left u := by
    simpa [z,u] using actual_ok G harms r 0 n hr (by decide)
  have vr : G.model.ok z.right v := by
    simpa [z,v] using actual_ok G harms r 2 n hr (by decide)
  have L₀ : G.model.raw z.left (move I z.left 0).lowerId = uAt (4*r) := by
    simpa [z,endpointID] using actual_label G hdim hlab r 0 hr (by decide)
  have L₁ : G.model.raw z.left (move I z.left 0).upperId = uAt (4*r+1) := by
    simpa [z,endpointID] using actual_label G hdim hlab r 1 hr (by decide)
  have R₀ : G.model.raw z.right (move I z.right 0).lowerId = uAt (4*r+2) := by
    simpa [z,endpointID] using actual_label G hdim hlab r 2 hr (by decide)
  have R₁ : G.model.raw z.right (move I z.right 0).upperId = uAt (4*r+3) := by
    simpa [z,endpointID] using actual_label G hdim hlab r 3 hr (by decide)
  have wL := word_same_on_arm _ _ n al.2.2.2.2.1
  have wR := word_same_on_arm _ _ n al.2.2.2.2.2.2
  have DL : anchorDen G.model z.left u / ev^n = denV r 0 (rho^n) := by
    rw [anchor_from_checked_lower G z.left (addressCheck_sound h).1 u _ L₀]
    simpa [u,physicalDen] using arm_den r 0 n hr (by decide)
  have DR : anchorDen G.model z.right v / ev^n = denV r 2 (rho^n) := by
    rw [anchor_from_checked_lower G z.right (addressCheck_sound h).2.1 v _ R₀]
    simpa [v,physicalDen] using arm_den r 2 n hr (by decide)
  have hp : 0 < ev^n := pow_pos (by linarith [ev_gt_one]) _
  have hb := exact_ratio_all_scales r hr _ (scale_mem n)
  have hbin : (denV r 0 (rho^n)/denV r 2 (rho^n))^2 ∈
      Set.Icc (seedCut z.exp : ℝ) (seedCut (z.exp+1) : ℝ) := by
    simpa only [z,al.2.1] using hb
  have epL₀ : tailMap u (G.model.raw z.left (move I z.left 0).lowerId) =
      tailMap [one,two,one,two] p + rho^n * disp (4*r) (rho^n) := by
    rw [L₀]; dsimp only [u]; rw [arm_disp _ _ (by omega)]
    simpa using congrArg (fun w : Word => tailMap w p + rho^n * disp (4*r) (rho^n))
      (seed_data r 0 hr (by decide)).2
  have epL₁ : tailMap u (G.model.raw z.left (move I z.left 0).upperId) =
      tailMap [one,two,one,two] p + rho^n * disp (4*r+1) (rho^n) := by
    rw [L₁]; dsimp only [u]; rw [←wL,arm_disp _ _ (by omega)]
    simpa using congrArg (fun w : Word => tailMap w p + rho^n * disp (4*r+1) (rho^n))
      (seed_data r 1 hr (by decide)).2
  have epR₀ : tailMap v (G.model.raw z.right (move I z.right 0).lowerId) =
      tailMap [one,three,one,one] p + rho^n * disp (4*r+2) (rho^n) := by
    rw [R₀]; dsimp only [v]; rw [arm_disp _ _ (by omega)]
    simpa using congrArg (fun w : Word => tailMap w p + rho^n * disp (4*r+2) (rho^n))
      (seed_data r 2 hr (by decide)).2
  have epR₁ : tailMap v (G.model.raw z.right (move I z.right 0).upperId) =
      tailMap [one,three,one,one] p + rho^n * disp (4*r+3) (rho^n) := by
    rw [R₁]; dsimp only [v]; rw [←wR,arm_disp _ _ (by omega)]
    simpa using congrArg (fun w : Word => tailMap w p + rho^n * disp (4*r+3) (rho^n))
      (seed_data r 3 hr (by decide)).2
  obtain ⟨s,hs,ht,he⟩ := address_constructs_scaled_band G h u v ul vr (ev^n) (rho^n)
    _ _ _ _ _ _ _ _ hp DL DR hbin epL₀ epL₁ epR₀ epR₁
  refine ⟨s,hs,ht,?_,?_⟩
  · rw [he]
    simp only [pointAt,normalized_eq,height,z]
    congr 1 <;> ring
  · intro k
    rw [hs,ht,joinAt_from_exact_four_endpoints G z.left z.right u v
      _ _ _ _ _ _ _ _ epL₀ epL₁ epR₀ epR₁]
    rw [pointAt,normalized_eq,height]
    ring

#print axioms actual_row_at_scale
end Berstein.TernaryAnnulus.Bands
