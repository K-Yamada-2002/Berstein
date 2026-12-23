import AnnulusScaleHeightGate
import RightNormalizedGlue

namespace Berstein.RightAnnulus
open HallRay.ContinuedFraction Berstein.QBounds Berstein.GraphCertificate Berstein.TernaryGraphLift
open Berstein.SemanticAtlas Berstein.FixedExceptionSuffix Berstein.GuardCases Berstein.GuardTree
open Berstein.PeriodicLabels Berstein.CFPrefixBounds Set Filter

noncomputable def limitHeight : ℝ := 3+tailMap leftAlphaWord pP+tailMap rightAlphaWord pP

def alphaBox : QBounds :=
  ((point 3).add (enclose leftAlphaWord pBox)).add (enclose rightAlphaWord pBox)

theorem alpha_box : alphaBox.mem limitHeight := by
  have hl := enclose_sound leftAlphaWord pBox (by decide +kernel) p_box
  have hr := enclose_sound rightAlphaWord pBox (by decide +kernel) p_box
  exact add_sound _ _ _ _
    (add_sound _ _ _ _ (by simpa only [Rat.cast_ofNat] using point_sound 3) hl) hr

def lowBox (I : Input) (D : Atlas) (s : SeedPair) (Z : QBounds) : QBounds :=
  totalOffsetBox I D s Z s.bandsLo
def highBox (I : Input) (D : Atlas) (s : SeedPair) (Z : QBounds) : QBounds :=
  totalOffsetBox I D s Z s.bandsHi

def cap : ℚ := 452078001/100000000

def checkHeightSeed (I : Input) (D : Atlas) (s : SeedPair) : Bool :=
  s.left.head == leftAlphaWord && s.right.head == rightAlphaWord &&
  pairOK I D s unitScaleBox &&
  decide (cap ≤ (alphaBox.add (unitScaleBox.mul (lowBox I D s unitScaleBox))).lo)

def checkNeighbors (I : Input) (D : Atlas) (a b : SeedPair) : Bool :=
  decide ((lowBox I D b unitScaleBox).hi ≤ (highBox I D a unitScaleBox).lo)

def checkScaleLink (I : Input) (D : Atlas) (first last : SeedPair) : Bool :=
  decide ((scaleBox.mul (lowBox I D first unitScaleBox)).hi ≤ (highBox I D last unitScaleBox).lo)

def checkFirst (I : Input) (D : Atlas) (s : SeedPair) (hi : ℚ) : Bool :=
  pairOK I D s scaleBox &&
    decide ((alphaBox.add (scaleBox.mul (lowBox I D s scaleBox))).hi ≤ hi)

theorem cap_height {I : Input} {D : Atlas} {p : Profile} (G : Good I D p) (s : SeedPair)
    (lc : s.left.state < I.states) (rc : s.right.state < I.states) (n : Nat)
    (ok : checkHeightSeed I D s = true) :
    (cap : ℝ) ≤ joinAt G.model s.left.state s.right.state
       (s.left.word (n+1)) (s.right.word (n+1)) s.bandsLo := by
  simp only [checkHeightSeed,Bool.and_eq_true,beq_iff_eq,decide_eq_true_eq] at ok
  obtain ⟨⟨⟨el,er⟩,gate⟩,le⟩ := ok
  rw [actual_height_eq,el,er]
  have Z := unit_scale_mem (scale_range n)
  have L := total_offset_box G s lc rc _ Z s.bandsLo gate
  have E := add_sound _ _ _ _ alpha_box (mul_sound _ _ _ _ Z L)
  exact (Rat.cast_le.mpr le).trans E.1

theorem neighbors_sound {I : Input} {D : Atlas} {p : Profile} (G : Good I D p) (a b : SeedPair)
    (al : a.left.state < I.states) (ar : a.right.state < I.states)
    (bl : b.left.state < I.states) (br : b.right.state < I.states)
    (pa : pairOK I D a unitScaleBox = true) (pb : pairOK I D b unitScaleBox = true)
    (h : checkNeighbors I D a b = true) {z : ℝ} (hz : unitScaleBox.mem z) :
    totalOffset G.model b z b.bandsLo ≤ totalOffset G.model a z a.bandsHi :=
  (total_offset_box G b bl br _ hz b.bandsLo pb).2.trans
    ((Rat.cast_le.mpr (of_decide_eq_true h)).trans (total_offset_box G a al ar _ hz a.bandsHi pa).1)

theorem scale_link_sound {I : Input} {D : Atlas} {p : Profile} (G : Good I D p) (a b : SeedPair)
    (al : a.left.state < I.states) (ar : a.right.state < I.states)
    (bl : b.left.state < I.states) (br : b.right.state < I.states)
    (pa : pairOK I D a unitScaleBox = true) (pb : pairOK I D b unitScaleBox = true)
    (h : checkScaleLink I D a b = true) {z : ℝ} (hz : z ∈ Set.Icc 0 (scale mP pP)) :
    (scale mP pP)*totalOffset G.model a ((scale mP pP)*z) a.bandsLo ≤ totalOffset G.model b z b.bandsHi := by
  have t : (scale mP pP)*z ∈ Set.Icc 0 (scale mP pP) :=
    ⟨mul_nonneg period_scale_bounds.1.le hz.1, mul_le_of_le_one_right period_scale_bounds.1.le
      (hz.2.trans period_scale_bounds.2.le)⟩
  have L := total_offset_box G a al ar _ (unit_scale_mem t) a.bandsLo pa
  have R := total_offset_box G b bl br _ (unit_scale_mem hz) b.bandsHi pb
  have L' := mul_sound _ _ _ _ scale_box L
  exact L'.2.trans ((Rat.cast_le.mpr (of_decide_eq_true h)).trans R.1)

theorem first_sound {I : Input} {D : Atlas} {p : Profile} (G : Good I D p) (s : SeedPair)
    (lc : s.left.state < I.states) (rc : s.right.state < I.states)
    (hi : ℚ) (h : checkFirst I D s hi = true) :
    limitHeight + (scale mP pP)*totalOffset G.model s (scale mP pP) s.bandsLo ≤ (hi : ℝ) := by
  have ⟨g,p⟩ := Bool.and_eq_true_iff.mp h
  have w := total_offset_box G s lc rc _ scale_box s.bandsLo g
  exact (add_sound _ _ _ _ alpha_box (mul_sound _ _ _ _ scale_box w)).2.trans
    (Rat.cast_le.mpr (of_decide_eq_true p))

#print axioms cap_height
#print axioms neighbors_sound
#print axioms scale_link_sound
#print axioms first_sound
end Berstein.RightAnnulus
