import TernaryGraphLift
import TernaryGraphStep

namespace Berstein.TernaryGraphLift
open HallRay.ContinuedFraction Berstein.GraphCertificate
open Berstein.GuardCases

/-- The genuine continuant denominator used by normalized graph rows. -/
noncomputable def anchorDen {I : Input} {p : Profile} (M : Model I p)
    (i : Nat) (w : Word) : ℝ :=
  (mobiusCoeffs w).C + (mobiusCoeffs w).D * M.raw i (side I i).anchor

theorem anchorDen_pos {I : Input} {p : Profile} (M : Model I p) (i : Nat) (w : Word) :
    0 < anchorDen M i w := by
  have C : (0 : ℝ) < (mobiusCoeffs w).C := by exact_mod_cast mobius_C_pos w
  have A := (M.rawUnit i (side I i).anchor).1
  unfold anchorDen
  positivity

theorem scale_ratio_from_den {I : Input} {p : Profile} (M : Model I p)
    (l r : Nat) (u v : Word) :
    scale M r v / scale M l u = (anchorDen M l u / anchorDen M r v)^2 := by
  change (1 / (anchorDen M r v)^2) / (1 / (anchorDen M l u)^2) =
    (anchorDen M l u / anchorDen M r v)^2
  rw [div_pow, div_div_eq_mul_div, div_one]
  simp [div_eq_mul_inv, mul_comm]

/-- Cancelling a common positive scale from the two exact continuants. -/
theorem scale_ratio_from_normalized {I : Input} {p : Profile} (M : Model I p)
    (l r : Nat) (u v : Word) (q DL DR : ℝ) (hq : 0 < q)
    (hl : anchorDen M l u / q = DL) (hr : anchorDen M r v / q = DR) :
    scale M r v / scale M l u = (DL / DR)^2 := by
  rw [scale_ratio_from_den, ← hl, ← hr]
  rw [div_div_div_cancel_right₀ hq.ne']

/-- A checked symbolic or physical row can use exact denominator ratios
instead of a fixed rational outer box, which is needed in the 33 annuli. -/
noncomputable def rowFromNormalized {I : Input} {p : Profile} {M : Model I p}
    {alive : ByteArray} (l r : Nat) (u v : Word) (k j : Nat)
    (hl : l < I.states) (hr : r < I.states) (hu : M.ok l u) (hv : M.ok r v)
    (hk : k < I.bins) (hj : j < I.types) (ha : adopted I alive (l*I.states+r) k j = true)
    (q DL DR : ℝ) (hq : 0 < q)
    (hDL : anchorDen M l u / q = DL) (hDR : anchorDen M r v / q = DR)
    (hbin : (DL / DR)^2 ∈ Set.Icc (M.cuts k) (M.cuts (k+1))) : RealRow I M alive where
  li := l
  ri := r
  left := u
  right := v
  lbound := hl
  rbound := hr
  lok := hu
  rok := hv
  k := k
  j := j
  kbound := hk
  jbound := hj
  adoptedRow := ha
  ratio := (scale_ratio_from_normalized M l r u v q DL DR hq hDL hDR).symm ▸ hbin

#print axioms scale_ratio_from_normalized
#print axioms rowFromNormalized
end Berstein.TernaryGraphLift
