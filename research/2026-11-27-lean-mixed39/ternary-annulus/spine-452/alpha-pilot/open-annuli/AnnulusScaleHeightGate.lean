import AnnulusScaleRatioGate

namespace Berstein.RightAnnulus
open HallRay.ContinuedFraction Berstein.QBounds Berstein.GraphCertificate Berstein.TernaryGraphLift
open Berstein.SemanticAtlas Berstein.FixedExceptionSuffix Berstein.GuardCases Berstein.GuardTree
open Berstein.PeriodicLabels

def endBox (h s : Word) (X Z : QBounds) : QBounds :=
  let F := (plusTop h pBox).divPos (plusBottom h pBox)
  let A := (plusTop h qBox).sub (F.mul (plusBottom h qBox))
  let B := ((pBox.mul (plusBottom s X)).sub (plusTop s X)).divPos dBox
  (A.mul B).divPos (denBox h s X Z)

def endOK (h s : Word) (X Z : QBounds) : Bool :=
  (plusBottom h pBox).positiveTest && (denBox h s X Z).positiveTest

theorem end_box_sound (h s : Word) (X Z : QBounds) {x z : ℝ}
    (hx : X.mem x) (hz : Z.mem z) (ok : endOK h s X Z = true) :
    (endBox h s X Z).mem (endpointOffset h s x z) := by
  have ⟨hp,hd⟩ := Bool.and_eq_true_iff.mp ok
  have fp := divPos_sound _ _ _ _ (plusTop_sound h pBox p_box) (plusBottom_sound h pBox p_box)
    (of_decide_eq_true hp)
  have E : top (cfM h) pP 1 / bottom (cfM h) pP 1 = (cfM h).eval pP := by
    simp [top,bottom,Mobius.eval]
  rw [E] at fp
  have a := sub_sound _ _ _ _ (plusTop_sound h qBox q_box) (mul_sound _ _ _ _ fp (plusBottom_sound h qBox q_box))
  have b := divPos_sound _ _ _ _
    (sub_sound _ _ _ _ (mul_sound _ _ _ _ p_box (plusBottom_sound s X hx)) (plusTop_sound s X hx))
    (sub_sound _ _ _ _ p_box q_box) (by decide +kernel)
  have d := den_box h s X Z hx hz
  exact divPos_sound _ _ _ _ (mul_sound _ _ _ _ a b) d (of_decide_eq_true hd)

def lowerID (I : Input) (a : SeedArm) : Nat := (move I a.state 0).lowerId
def upperID (I : Input) (a : SeedArm) : Nat := (move I a.state 0).upperId

def pairOK (I : Input) (D : Atlas) (s : SeedPair) (Z : QBounds) : Bool :=
  endOK s.left.head s.left.post (tightRaw D s.left.state (lowerID I s.left)) Z &&
  endOK s.left.head s.left.post (tightRaw D s.left.state (upperID I s.left)) Z &&
  endOK s.right.head s.right.post (tightRaw D s.right.state (lowerID I s.right)) Z &&
  endOK s.right.head s.right.post (tightRaw D s.right.state (upperID I s.right)) Z

def mixBox (q : ℚ) (a b : QBounds) : QBounds :=
  ((point (1-q)).mul a).add ((point q).mul b)

theorem mix_box_sound (q : ℚ) (A B : QBounds) {a b : ℝ} (ha : A.mem a) (hb : B.mem b) :
    (mixBox q A B).mem (Berstein.DirectChart.mix (q : ℝ) a b) := by
  simpa [mixBox,Berstein.DirectChart.mix] using add_sound _ _ _ _
    (mul_sound _ _ _ _ (point_sound (1-q)) ha) (mul_sound _ _ _ _ (point_sound q) hb)

def armOffsetBox (I : Input) (D : Atlas) (a : SeedArm) (Z : QBounds) (q : ℚ) : QBounds :=
  mixBox q
    (endBox a.head a.post (tightRaw D a.state (lowerID I a)) Z)
    (endBox a.head a.post (tightRaw D a.state (upperID I a)) Z)

def totalOffsetBox (I : Input) (D : Atlas) (s : SeedPair) (Z : QBounds) (q : ℚ) : QBounds :=
  (armOffsetBox I D s.left Z q).add (armOffsetBox I D s.right Z q)

noncomputable def armOffset {I : Input} {p : Profile} (M : Model I p) (a : SeedArm) (z q : ℝ) : ℝ :=
  Berstein.DirectChart.mix q
    (endpointOffset a.head a.post (M.raw a.state (lowerID I a)) z)
    (endpointOffset a.head a.post (M.raw a.state (upperID I a)) z)

noncomputable def totalOffset {I : Input} {p : Profile} (M : Model I p) (s : SeedPair) (z q : ℝ) : ℝ :=
  armOffset M s.left z q+armOffset M s.right z q

theorem arm_offset_box {I : Input} {D : Atlas} {p : Profile} (G : Good I D p)
    (a : SeedArm) (bound : a.state < I.states) (Z : QBounds) {z : ℝ} (hz : Z.mem z) (q : ℚ)
    (oklo : endOK a.head a.post (tightRaw D a.state (lowerID I a)) Z = true)
    (okhi : endOK a.head a.post (tightRaw D a.state (upperID I a)) Z = true) :
    (armOffsetBox I D a Z q).mem (armOffset G.model a z q) := by
  have F := G.side_facts a.state bound
  have hl : lowerID I a < (side I a.state).tails.size := by
    rw [lowerID,F.header.2.1];exact F.header.1
  have hr : upperID I a < (side I a.state).tails.size := F.header.2.2.1
  exact mix_box_sound _ _ _
    (end_box_sound _ _ _ _ (tight_raw_sound G _ _ bound hl) hz oklo)
    (end_box_sound _ _ _ _ (tight_raw_sound G _ _ bound hr) hz okhi)

theorem total_offset_box {I : Input} {D : Atlas} {p : Profile} (G : Good I D p)
    (s : SeedPair) (lc : s.left.state < I.states) (rc : s.right.state < I.states)
    (Z : QBounds) {z : ℝ} (hz : Z.mem z) (q : ℚ) (ok : pairOK I D s Z = true) :
    (totalOffsetBox I D s Z q).mem (totalOffset G.model s z q) := by
  unfold pairOK at ok
  simp only [Bool.and_eq_true] at ok
  obtain ⟨⟨⟨l0,l1⟩,r0⟩,r1⟩ := ok
  exact add_sound _ _ _ _ (arm_offset_box G s.left lc Z hz q l0 l1)
    (arm_offset_box G s.right rc Z hz q r0 r1)

theorem actual_height_eq {I : Input} {p : Profile} (M : Model I p) (s : SeedPair) (q : ℝ) (n : Nat) :
    joinAt M s.left.state s.right.state (s.left.word n) (s.right.word n) q =
      3+tailMap s.left.head pP+tailMap s.right.head pP+
        (scale mP pP)^n * totalOffset M s ((scale mP pP)^n) q := by
  unfold joinAt endAt SeedArm.word
  rw [mix_period _ _ _ _ _ _ (M.rawUnit _ _).1 (M.rawUnit _ _).1,
      mix_period _ _ _ _ _ _ (M.rawUnit _ _).1 (M.rawUnit _ _).1]
  unfold totalOffset armOffset lowerID upperID
  ring

def unitScaleBox : QBounds := ⟨0,scaleBox.hi⟩

theorem unit_scale_mem {z : ℝ} (h : z ∈ Set.Icc 0 (scale mP pP)) : unitScaleBox.mem z :=
  ⟨by simpa [unitScaleBox] using h.1,h.2.trans scale_box.2⟩

#print axioms end_box_sound
#print axioms total_offset_box
#print axioms actual_height_eq
end Berstein.RightAnnulus
