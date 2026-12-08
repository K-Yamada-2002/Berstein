import AnnulusAddresses
import AtlasProof

namespace Berstein.AnnulusAddresses
open HallRay.ContinuedFraction Berstein.GraphCertificate Berstein.TernaryGraphLift
open Berstein.SemanticAtlas

/-- The rational power expression used in the all-scale endpoint tables. -/
def seedCut (b : ℤ) : ℚ :=
  if b ≥ 0 then (51/50 : ℚ)^b.toNat else (50/51 : ℚ)^(-b).toNat

theorem seedCut_eq (b : ℤ) :
    seedCut b = (51/50 : ℚ)^b := by
  cases b with
  | ofNat n => simp [seedCut]
  | negSucc n =>
    have h : ¬ (0 : ℤ) ≤ Int.negSucc n := by omega
    have t : (-Int.negSucc n).toNat = n+1 := by omega
    have inv : (50/51 : ℚ) = (51/50 : ℚ)⁻¹ := by norm_num
    simp only [seedCut,h,if_false,t,zpow_negSucc,inv,inv_pow]

theorem model_cut_at_exp {I : Input} {D : Atlas} {p : Berstein.GuardCases.Profile}
    (G : Good I D p) (k : Nat) (b : ℤ) (h : I.firstExponent + (k : ℤ) = b) :
    G.model.cuts k = (seedCut b : ℝ) := by
  change ((cutQ I k : ℚ) : ℝ) = _
  unfold cutQ
  rw [h,seedCut_eq]

/-- The model cut intervals use exact powers, not the stored rational
enclosures of those powers. This consumes the typed seed exponent. -/
theorem address_constructs_row_by_exp {I : Input} {D : Atlas} {A : ByteArray}
    {z : Address} {p : Berstein.GuardCases.Profile} (G : Good I D p)
    (h : addrCheck I A z = true)
    (u v : Word) (hu : G.model.ok z.left u) (hv : G.model.ok z.right v)
    (q DL DR : ℝ) (hq : 0 < q)
    (hDL : anchorDen G.model z.left u / q = DL)
    (hDR : anchorDen G.model z.right v / q = DR)
    (hbin : (DL/DR)^2 ∈ Set.Icc (seedCut z.exp : ℝ) (seedCut (z.exp+1) : ℝ)) :
    ∃ s : RealRow I G.model A,
      s.left = u ∧ s.right = v ∧
      s.target = Set.Icc
        (joinAt G.model z.left z.right u v (((z.j-1 : Nat) : ℚ)/32 : ℚ))
        (joinAt G.model z.left z.right u v (((z.j+1 : Nat) : ℚ)/32 : ℚ)) := by
  have hb := (addressCheck_sound h).2.2.2.2.1
  have hn : I.firstExponent + ((z.k+1 : Nat) : ℤ) = z.exp+1 := by omega
  apply address_constructs_row G.model h u v hu hv q DL DR hq hDL hDR
  simpa only [model_cut_at_exp G z.k z.exp hb, model_cut_at_exp G (z.k+1) (z.exp+1) hn] using hbin

#print axioms address_constructs_row_by_exp
end Berstein.AnnulusAddresses
