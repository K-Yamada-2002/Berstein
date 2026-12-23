import FixedExceptionLimit
import RightPeriodNormalization

/-! A row can be constructed from actual algebraic ratio/endpoints, not only
from the finite QBounds display produced by checkWideRoot. The accepted row
bits and its rational band cover are still checked by the original gate. -/
namespace Berstein.RightAnnulus
open HallRay.ContinuedFraction Berstein.GraphCertificate Berstein.TernaryGraphLift
open Berstein.SemanticAtlas Berstein.FixedExceptionSuffix Berstein.GuardCases Berstein.GuardTree

theorem value_eq (w : Word) (x : ℝ) (hx : 0 ≤ x) :
    (cfM w).eval x = tailMap w x := by
  rw [tailMap_eq_mobius w x hx]
  simp [cfM,Mobius.eval,add_comm]

theorem scale_ratio_eq (l r : Word) (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    Normalization.scale r b / Normalization.scale l a =
      (bottom (cfM l) a 1 / bottom (cfM r) b 1)^2 := by
  have hA := bottom_cf_pos l a ha
  have hB := bottom_cf_pos r b hb
  simp only [Normalization.scale]
  have E (w : Word) (x : ℝ) :
      (mobiusCoeffs w).C+(mobiusCoeffs w).D*x = bottom (cfM w) x 1 := by
    simp [cfM,bottom,add_comm]
  rw [E r b,E l a]
  field_simp [hA.ne',hB.ne']

noncomputable def endpointOffset (h s : Word) (x z : ℝ) : ℝ :=
  ((top (cfM h) qP 1-(cfM h).eval pP*bottom (cfM h) qP 1) *
    coeffQ pP qP (top (cfM s) x 1) (bottom (cfM s) x 1)) /
    affineDen (cfM h) (cfM s) pP qP x z

theorem tail_period_eq (h s : Word) (n : Nat) (x : ℝ) (hx : 0 ≤ x) :
    tailMap (h++repeatWord period n++s) x =
      tailMap h pP + (scale mP pP)^n * endpointOffset h s x ((scale mP pP)^n) := by
  have gp : 0 < growth mP pP := by
    simpa only [cfM_period,bottom,growth,mul_one] using bottom_cf_pos period pP period_bounds.1.1
  have hD := (bottom_cf_pos h pP period_bounds.1.1).ne'
  have hE : affineDen (cfM h) (cfM s) pP qP x ((scale mP pP)^n) ≠ 0 := by
    rw [← period_word_den]
    exact (div_pos (bottom_cf_pos _ x hx) (pow_pos gp n)).ne'
  have P := period_word_displacement h s n x hD hE
  rw [value_eq _ _ hx, value_eq _ _ period_bounds.1.1] at P
  unfold endpointOffset
  rw [value_eq _ _ period_bounds.1.1,← mul_div_assoc]
  linarith only [P]

theorem mix_period (h s : Word) (n : Nat) (x y θ : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    Berstein.DirectChart.mix θ (tailMap (h++repeatWord period n++s) x)
      (tailMap (h++repeatWord period n++s) y) =
    tailMap h pP + (scale mP pP)^n *
      Berstein.DirectChart.mix θ (endpointOffset h s x ((scale mP pP)^n))
        (endpointOffset h s y ((scale mP pP)^n)) := by
  rw [tail_period_eq _ _ _ _ hx,tail_period_eq _ _ _ _ hy]
  unfold Berstein.DirectChart.mix
  ring

def rootBands (I : Input) (alive : ByteArray) (l r k : Nat) (lo hi : ℚ) (types : List Nat) : Bool :=
  FiniteCover.check (fun j : Nat => ⟨(band I j).lo,(band I j).hi⟩)
    (fun a b : ℚ => decide (a≤b))
    (fun j => decide (j < I.types) && adopted I alive (l*I.states+r) k j) lo hi types

theorem exact_address {I : Input} {p : Profile} {M : Model I p} {A : ByteArray}
    (l r k : Nat) (lh : l < I.states) (rh : r < I.states) (kb : k < I.bins)
    (u v : Word) (hl : M.ok l u) (hr : M.ok r v)
    (ratio : TernaryGraphLift.scale M r v / TernaryGraphLift.scale M l u ∈
      Set.Icc (M.cuts k) (M.cuts (k+1)))
    (lo hi : ℚ) (o : lo ≤ hi)
    (types : List Nat) (gate : rootBands I A l r k lo hi types = true)
    {x : ℝ} (h : x ∈ Set.Icc (joinAt M l r u v lo) (joinAt M l r u v hi)) :
    ∃ s : RealRow I M A, s.left = u ∧ s.right = v ∧ s.li = l ∧ s.ri = r ∧ x ∈ s.target := by
  have order : (lo : ℝ) ≤ (hi : ℝ) := Rat.cast_le.mpr o
  obtain ⟨θ,hθ,eθ⟩ := joinAt_param M l r u v order h
  obtain ⟨j,_,good,hj⟩ := FiniteCover.check_sound
    (fun j : ℕ => ⟨(band I j).lo,(band I j).hi⟩)
    (fun l r : ℚ => decide (l ≤ r))
    (fun j => decide (j < I.types) && adopted I A (l*I.states+r) k j)
    (fun q => (q : ℝ)) (fun _ _ h => Rat.cast_le.mpr (of_decide_eq_true h)) lo hi types gate θ hθ
  obtain ⟨jb,on⟩ := Bool.and_eq_true_iff.mp good
  let s : RealRow I M A := ⟨l,r,u,v,lh,rh,hl,hr,k,j,kb,of_decide_eq_true jb,on,ratio⟩
  have mono := joinAt_mono M l r u v hl hr
  exact ⟨s,rfl,rfl,rfl,rfl,(mono hj.1).trans eθ.le,eθ.symm.trans_le (mono hj.2)⟩

#print axioms scale_ratio_eq
#print axioms exact_address
#print axioms tail_period_eq
#print axioms mix_period
end Berstein.RightAnnulus
