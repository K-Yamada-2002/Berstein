import AnnulusScaleAddress

namespace Berstein.RightAnnulus
open HallRay.ContinuedFraction Berstein.QBounds Berstein.GraphCertificate Berstein.TernaryGraphLift
open Berstein.SemanticAtlas Berstein.FixedExceptionSuffix Berstein.GuardCases Berstein.GuardTree
open Berstein.PeriodicLabels

def plusBottom (w : Word) (x : QBounds) : QBounds :=
  ((point ((mobiusCoeffs w).D : ℚ)).mul x).add (point ((mobiusCoeffs w).C : ℚ))

def plusTop (w : Word) (x : QBounds) : QBounds :=
  ((point ((mobiusCoeffs w).B : ℚ)).mul x).add (point ((mobiusCoeffs w).A : ℚ))

theorem plusBottom_sound (w : Word) (b : QBounds) {x : ℝ} (h : b.mem x) :
    (plusBottom w b).mem (bottom (cfM w) x 1) := by
  simpa [cfM,bottom,plusBottom] using add_sound _ _ _ _
    (mul_sound _ _ _ _ (point_sound ((mobiusCoeffs w).D : ℚ)) h)
    (point_sound ((mobiusCoeffs w).C : ℚ))

theorem plusTop_sound (w : Word) (b : QBounds) {x : ℝ} (h : b.mem x) :
    (plusTop w b).mem (top (cfM w) x 1) := by
  simpa [cfM,top,plusTop] using add_sound _ _ _ _
    (mul_sound _ _ _ _ (point_sound ((mobiusCoeffs w).B : ℚ)) h)
    (point_sound ((mobiusCoeffs w).A : ℚ))

def qBox : QBounds := (point (-143/144)).sub pBox
theorem q_box : qBox.mem qP := by
  have e : qP = ((-143/144 : ℚ) : ℝ)-pP := by unfold qP pP; norm_num; ring
  rw [e]
  exact sub_sound _ _ _ _ (point_sound _) p_box

def dBox : QBounds := pBox.sub qBox
def lambdaBox : QBounds := plusBottom period pBox
def scaleBox : QBounds := (point 1).divPos (lambdaBox.mul lambdaBox)

theorem scale_box : scaleBox.mem (scale mP pP) := by
  have e : lambdaBox.mem (growth mP pP) := by
    simpa [lambdaBox,cfM_period,bottom,growth] using plusBottom_sound period pBox p_box
  unfold scale
  rw [pow_two]
  exact divPos_sound _ _ _ _ (by simpa only [Rat.cast_one] using point_sound (1:ℚ))
    (mul_sound _ _ _ _ e e) (by decide +kernel)

def denBox (h s : Word) (x z : QBounds) : QBounds :=
  let C := plusTop s x
  let D := plusBottom s x
  let U := (C.sub (qBox.mul D)).divPos dBox
  let V := ((pBox.mul D).sub C).divPos dBox
  ((plusBottom h pBox).mul U).add ((z.mul (plusBottom h qBox)).mul V)

theorem den_box (h s : Word) (X Z : QBounds) {x z : ℝ} (hx : X.mem x) (hz : Z.mem z) :
    (denBox h s X Z).mem (affineDen (cfM h) (cfM s) pP qP x z) := by
  have C := plusTop_sound s X hx
  have D := plusBottom_sound s X hx
  have delta : dBox.mem (pP-qP) := sub_sound _ _ _ _ p_box q_box
  have U := divPos_sound _ dBox _ _ (sub_sound _ _ _ _ C (mul_sound _ _ _ _ q_box D)) delta (by decide +kernel)
  have V := divPos_sound _ dBox _ _ (sub_sound _ _ _ _ (mul_sound _ _ _ _ p_box D) C) delta (by decide +kernel)
  have P := plusBottom_sound h pBox p_box
  have Q := plusBottom_sound h qBox q_box
  have K := add_sound _ _ _ _ (mul_sound _ _ _ _ P U)
    (mul_sound _ _ _ _ (mul_sound _ _ _ _ hz Q) V)
  simpa only [denBox,affineDen,coeffP,coeffQ,bottom,growth,mul_one] using K

def anchorLabel (I : Input) (D : Atlas) (a : SeedArm) : Label :=
  label D (idx D a.state (move I a.state 0).lowerId)

def tightAnchor (I : Input) (D : Atlas) (a : SeedArm) : QBounds :=
  encloseLabel (anchorLabel I D a) 65

def armDenBox (I : Input) (D : Atlas) (a : SeedArm) (Z : QBounds) : QBounds :=
  denBox a.head a.post (tightAnchor I D a) Z

def ratioBoxOK (I : Input) (D : Atlas) (s : SeedPair) (Z : QBounds) : Bool :=
  let X := armDenBox I D s.left Z
  let Y := armDenBox I D s.right Z
  let R := X.divPos Y
  let Q := R.mul R
  X.positiveTest && Y.positiveTest &&
    decide (cutQ I s.bin ≤ Q.lo ∧ Q.hi ≤ cutQ I (s.bin+1))

def checkScaleRatio (I : Input) (D : Atlas) (s : SeedPair) : Bool :=
  ratioBoxOK I D s (point 0) && ratioBoxOK I D s scaleBox

def tightRaw (D : Atlas) (i j : Nat) : QBounds :=
  encloseLabel (label D (idx D i j)) 65

theorem tight_raw_sound {I : Input} {D : Atlas} {p : Profile} (G : Good I D p)
    (i j : Nat) (hi : i < I.states) (hj : j < (side I i).tails.size) :
    (tightRaw D i j).mem (G.model.raw i j) := by
  have h := (G.side_facts i hi).raw j hj
  have index : idx D i j < D.labels.size :=
    of_decide_eq_true (Bool.and_eq_true_iff.mp h).1
  have H := G.labels _ index
  simp only [checkLabel,allDigits,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true] at H
  exact encloseLabel_sound _ 65 H.1.1.1.1 H.1.1.1.2

theorem tight_anchor_sound {I : Input} {D : Atlas} {p : Profile} (G : Good I D p)
    (a : SeedArm) (ha : a.state < I.states) :
    (tightAnchor I D a).mem (G.model.raw a.state (move I a.state 0).lowerId) := by
  have facts := G.side_facts a.state ha
  have i : (move I a.state 0).lowerId < (side I a.state).tails.size := by
    rw [facts.header.2.1]; exact facts.header.1
  exact tight_raw_sound G _ _ ha i

theorem ratio_box_sound {I : Input} {D : Atlas} {p : Profile} (G : Good I D p)
    (s : SeedPair) (lc : s.left.state < I.states) (rc : s.right.state < I.states)
    (Z : QBounds) {z : ℝ} (hz : Z.mem z) (ok : ratioBoxOK I D s Z = true) :
    let x := G.model.raw s.left.state (move I s.left.state 0).lowerId
    let y := G.model.raw s.right.state (move I s.right.state 0).lowerId
    let X := affineDen (cfM s.left.head) (cfM s.left.post) pP qP x z
    let Y := affineDen (cfM s.right.head) (cfM s.right.post) pP qP y z
    0 < X ∧ 0 < Y ∧ (X/Y)^2 ∈ Set.Icc (cutQ I s.bin : ℝ) (cutQ I (s.bin+1) : ℝ) := by
  dsimp only
  have l := den_box s.left.head s.left.post _ Z (tight_anchor_sound G s.left lc) hz
  have r := den_box s.right.head s.right.post _ Z (tight_anchor_sound G s.right rc) hz
  simp only [ratioBoxOK,Bool.and_eq_true, decide_eq_true_eq] at ok
  obtain ⟨⟨l0,r0⟩,inL,inR⟩ := ok
  have J := divPos_sound _ _ _ _ l r (of_decide_eq_true r0)
  have P := mul_sound _ _ _ _ J J
  refine ⟨positiveTest_sound _ _ l l0,positiveTest_sound _ _ r r0,?_⟩
  rw [pow_two]
  exact ⟨(Rat.cast_le.mpr inL).trans P.1,P.2.trans (Rat.cast_le.mpr inR)⟩

theorem sqrt_sandwich {lo hi x : ℝ} (_l : 0 ≤ lo) (h : 0 ≤ hi) (p : 0 ≤ x) :
    x^2 ∈ Set.Icc lo hi ↔ x ∈ Set.Icc (Real.sqrt lo) (Real.sqrt hi) := by
  constructor
  · intro z
    exact ⟨(Real.sqrt_le_iff.mpr ⟨p,z.1⟩),(Real.le_sqrt p h).mpr z.2⟩
  · intro z
    exact ⟨(Real.sqrt_le_iff.mp z.1).2,(Real.le_sqrt p h).mp z.2⟩

theorem scale_ratio_certificate {I : Input} {D : Atlas} {p : Profile} (G : Good I D p)
    (s : SeedPair) (lc : s.left.state < I.states) (rc : s.right.state < I.states)
    (bk : s.bin < I.bins) (ok : checkScaleRatio I D s = true) (n : Nat) :
    TernaryGraphLift.scale G.model s.right.state (s.right.word (n+1)) /
      TernaryGraphLift.scale G.model s.left.state (s.left.word (n+1)) ∈
        Set.Icc (G.model.cuts s.bin) (G.model.cuts (s.bin+1)) := by
  let x := G.model.raw s.left.state (move I s.left.state 0).lowerId
  let y := G.model.raw s.right.state (move I s.right.state 0).lowerId
  have ⟨h0,h1⟩ := Bool.and_eq_true_iff.mp ok
  obtain ⟨a0,b0,m0⟩ := ratio_box_sound G s lc rc _ (point_sound 0) h0
  simp only [Rat.cast_zero] at a0 b0 m0
  obtain ⟨a1,b1,m1⟩ := ratio_box_sound G s lc rc _ scale_box h1
  have cle (k : Nat) (hk : k ≤ I.bins) : (0 : ℝ) ≤ cutQ I k := by
    have h := G.cuts k hk
    simp only [checkCut, decide_eq_true_eq] at h
    exact (by norm_num : (0 : ℝ) ≤ ((1/25 : ℚ) : ℝ)).trans (Rat.cast_le.mpr h.2.2.1)
  have m0 := (sqrt_sandwich (cle _ (by omega)) (cle _ (by omega)) (div_pos a0 b0).le).mp m0
  have m1 := (sqrt_sandwich (cle _ (by omega)) (cle _ (by omega)) (div_pos a1 b1).le).mp m1
  have frac := period_ratio_all s.left.head s.left.post s.right.head s.right.post x y
    (Real.sqrt (cutQ I s.bin : ℝ)) (Real.sqrt (cutQ I (s.bin+1) : ℝ)) (n+1) (by omega)
    b0 b1 m0 m1
  have xn : 0 ≤ x := (G.model.rawUnit s.left.state (move I s.left.state 0).lowerId).1
  have yn : 0 ≤ y := (G.model.rawUnit s.right.state (move I s.right.state 0).lowerId).1
  unfold TernaryGraphLift.scale
  rw [← (G.side_facts s.left.state lc).header.2.1, ← (G.side_facts s.right.state rc).header.2.1]
  change Normalization.scale (s.right.word (n+1)) y /
    Normalization.scale (s.left.word (n+1)) x ∈ Set.Icc (cutQ I s.bin : ℝ) (cutQ I (s.bin+1) : ℝ)
  rw [scale_ratio_eq _ _ _ _ xn yn]
  exact (sqrt_sandwich (cle _ (by omega)) (cle _ (by omega))
    (div_pos (bottom_cf_pos _ _ xn) (bottom_cf_pos _ _ yn)).le).mpr frac

#print axioms den_box
#print axioms scale_ratio_certificate
end Berstein.RightAnnulus
