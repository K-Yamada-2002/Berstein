import SparseGraphLift
import SuffixTransport
import TagPolynomial

namespace Berstein.SemanticAtlas
open HallRay.ContinuedFraction Berstein.GraphCertificate Berstein.GuardCases
open Berstein.PeriodicLabels Berstein.TernaryGraphLift Berstein.SuffixTransport
open Berstein.ActualShape Berstein.TagPolynomial Berstein.DirectChart

inductive Tag where
  | rat (d : Nat)
  | quad (P : Quadratic) (above : Bool)
  deriving Inhabited

def Tag.denotes (T : Tag) (x : ℝ) : Prop :=
  match T with
  | .rat d => x = d
  | .quad P above => eval P x = 0 ∧
      (if above then 0 < 2*(P.a : ℝ)*x+P.b else 2*(P.a : ℝ)*x+P.b < 0)

theorem Tag.unique (T : Tag) {a b : ℝ} (ha : T.denotes a) (hb : T.denotes b) : a = b := by
  cases T with
  | rat d => exact ha.trans hb.symm
  | quad P above =>
    obtain ⟨ra,sa⟩ := ha
    obtain ⟨rb,sb⟩ := hb
    apply unique_branch P ra rb
    cases above
    · exact Or.inr ⟨sa,sb⟩
    · exact Or.inl ⟨sa,sb⟩

noncomputable def Tag.factor (T : Tag) : ℝ := by
  classical
  exact
  if h : ∃ x : ℝ, T.denotes x then (1 / Classical.choose h)^2 else 0

theorem Tag.factor_eq (T : Tag) {x : ℝ} (h : T.denotes x) : T.factor = (1/x)^2 := by
  classical
  unfold Tag.factor
  split
  · rename_i hex
    rw [T.unique (Classical.choose_spec hex) h]
  · rename_i hn
    exact (hn ⟨x,h⟩).elim

def checkTag (w : Word) (l : Label) (b : QBounds) (T : Tag) : Bool :=
  match T with
  | .rat d => decide ((mobiusCoeffs w).D = 0 ∧ (mobiusCoeffs w).C = d)
  | .quad P above => samePoly (denPoly w l) P && branchCheck P (denBox w b) above

theorem checkTag_sound (w : Word) (l : Label) (b : QBounds) (T : Tag)
    (hl : l.per ≠ []) (hm : b.mem (val l)) (ht : checkTag w l b T = true) :
    T.denotes (den w l) := by
  cases T with
  | rat d =>
    have H : (mobiusCoeffs w).D = 0 ∧ (mobiusCoeffs w).C = d := of_decide_eq_true ht
    simp [Tag.denotes,den,H.1,H.2]
  | quad P above =>
    obtain ⟨a,c⟩ := Bool.and_eq_true_iff.mp ht
    exact ⟨poly_transfer _ _ a (den_root w l hl),branch_sound P _ above c (den_bounds w b hm)⟩

def fixedBounds (w : Word) (B : QBounds) : QBounds :=
  let D := denBox w B
  ⟨(1/D.hi)^2,(1/D.lo)^2⟩

theorem fixedBounds_sound (w : Word) (l : Label) (B : QBounds)
    (h0 : 0 ≤ B.lo) (h : B.mem (val l)) :
    (fixedBounds w B).mem ((1/den w l)^2) := by
  have hD := den_bounds w B h
  have pD : (0 : ℝ) < (denBox w B).lo := Rat.cast_pos.mpr (den_lo_pos w B h0)
  have hp : 0 < den w l := pD.trans_le hD.1
  have hi : (0 : ℝ) < (denBox w B).hi := hp.trans_le hD.2
  have lo := one_div_le_one_div_of_le hp hD.2
  have up := one_div_le_one_div_of_le pD hD.1
  simp only [fixedBounds,QBounds.mem,Rat.cast_pow,Rat.cast_div,Rat.cast_one]
  exact ⟨pow_le_pow_left₀ (by positivity) lo 2,pow_le_pow_left₀ (by positivity) up 2⟩

structure SideDesc where
  suffix : List Nat
  shape : QBounds
  idx : Array Nat
  deriving Inhabited

structure Atlas where
  labels : Array Label
  boxes : Array QBounds
  sideDesc : Array SideDesc
  extendBy : Array Word
  tags : Array (Option Tag)

abbrev desc (D : Atlas) (i : Nat) := D.sideDesc[i]?.getD default
abbrev label (D : Atlas) (j : Nat) := D.labels[j]?.getD default
abbrev lbox (D : Atlas) (j : Nat) := D.boxes[j]?.getD default
abbrev idx (D : Atlas) (i j : Nat) := (desc D i).idx[j]?.getD 0
abbrev ext (D : Atlas) (e : Nat) : Word := D.extendBy[e]?.getD []
abbrev tag (D : Atlas) (k : Nat) := (D.tags[k]?.getD none)
abbrev anchorId (I : Input) (D : Atlas) (i : Nat) := idx D i (side I i).anchor
abbrev cutQ (I : Input) (k : Nat) : ℚ := (51/50 : ℚ)^(I.firstExponent+(k:Int))

def allDigits (w : Word) : Bool := w.all (fun d => decide (d.val ≤ 3))

def checkLabel (D : Atlas) (j : Nat) : Bool :=
  let z := label D j
  allDigits z.pre && allDigits z.per && !z.per.isEmpty && validTail (lbox D j) &&
  decide (lbox D j = encloseLabel z 32)

def checkRaw (I : Input) (D : Atlas) (i j : Nat) : Bool :=
  decide (idx D i j < D.labels.size) && qSub (lbox D (idx D i j)) ((side I i).tails[j]?.getD default)

def checkCut (I : Input) (k : Nat) : Bool :=
  let q := cutQ I k
  decide ((grid I k).lo ≤ q ∧ q ≤ (grid I k).hi ∧ 1/25 ≤ q ∧ q ≤ 25)

def checkBand (I : Input) (j : Nat) : Bool :=
  let b := band I j
  decide (0 ≤ b.lo ∧ b.lo ≤ b.hi ∧ b.hi ≤ 1)

def checkSide (I : Input) (D : Atlas) (i : Nat) : Bool :=
  let F := side I i
  let S := desc D i
  let E := move I i 0
  let X := lbox D (idx D i E.lowerId)
  let Y := lbox D (idx D i E.upperId)
  decide (F.anchor < F.tails.size ∧ E.lowerId = F.anchor ∧ E.upperId < F.tails.size ∧
    E.state = (i : Int) ∧ F.transitions.size = I.extensions ∧ S.idx.size = F.tails.size ∧ 0 ≤ F.shape.lo) &&
  validTail S.shape && qSub S.shape F.shape &&
  (if F.parity then decide (Y.hi ≤ X.lo) else decide (X.hi ≤ Y.lo)) &&
  (List.range F.tails.size).all (checkRaw I D i)

def checkTransition (I : Input) (D : Atlas) (p : Profile) (i e : Nat) : Bool :=
  let T := move I i e
  if T.state < 0 then true else
  let j := T.state.toNat
  let w := ext D e
  let A := lbox D (anchorId I D i)
  let B := lbox D (anchorId I D j)
  let childLo := label D (idx D j (move I j 0).lowerId)
  let childHi := label D (idx D j (move I j 0).upperId)
  decide (j < I.states ∧ T.lowerId < (side I i).tails.size ∧ T.upperId < (side I i).tails.size) &&
  checkStep p (desc D i).suffix (w.map Subtype.val) (desc D j).suffix &&
  ((side I j).parity == ((side I i).parity != decide (w.length % 2 = 1))) &&
  qSub (CFPrefixBounds.enclose w.reverse (desc D i).shape) (desc D j).shape &&
  equalDigits (label D (idx D i T.lowerId)) (prepend w childLo) &&
  equalDigits (label D (idx D i T.upperId)) (prepend w childHi) &&
  (if T.constant = 0 then qSub (factorBounds w (desc D i).shape A B) T.derivative
   else match tag D T.constant with
     | none => false
     | some t =>
       equalDigits (label D (anchorId I D i)) (prepend w childLo) &&
       checkTag w childLo B t && qSub (fixedBounds w B) T.derivative)

def checkPair (I : Input) (D : Atlas) (j : Nat) : Bool :=
  let P := I.pairs[j]?.getD default
  decide (P.left < I.extensions ∧ P.right < I.extensions ∧
    0 < (ext D P.left).length + (ext D P.right).length)

def checkAtlas (I : Input) (D : Atlas) (p : Profile) : Bool :=
  decide (I.states = I.sides.size ∧ I.states = D.sideDesc.size ∧
    I.extensions = D.extendBy.size ∧ D.labels.size = D.boxes.size ∧ 0 < I.extensions) &&
  (List.range D.labels.size).all (checkLabel D) &&
  (List.range (I.bins+1)).all (checkCut I) &&
  (List.range I.types).all (checkBand I) &&
  (List.range I.extensions).all (fun e => allDigits (ext D e)) &&
  (List.range I.pairs.size).all (checkPair I D) &&
  (List.range I.states).all (checkSide I D) &&
  (List.range I.states).all (fun i => (List.range I.extensions).all (checkTransition I D p i))

structure Good (I : Input) (D : Atlas) (p : Profile) : Prop where
  dims : I.states = I.sides.size ∧ I.states = D.sideDesc.size ∧
    I.extensions = D.extendBy.size ∧ D.labels.size = D.boxes.size ∧ 0 < I.extensions
  labels : ∀ j < D.labels.size, checkLabel D j = true
  cuts : ∀ k ≤ I.bins, checkCut I k = true
  bands : ∀ j < I.types, checkBand I j = true
  extensions : ∀ e < I.extensions, allDigits (ext D e) = true
  pairs : ∀ j < I.pairs.size, checkPair I D j = true
  sides : ∀ i < I.states, checkSide I D i = true
  steps : ∀ i < I.states, ∀ e < I.extensions, checkTransition I D p i e = true

theorem checkAtlas_sound (I : Input) (D : Atlas) (p : Profile)
    (h : checkAtlas I D p = true) : Good I D p := by
  simp only [checkAtlas,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range] at h
  rcases h with ⟨⟨⟨⟨⟨⟨⟨d,a⟩,b⟩,c⟩,e⟩,f⟩,g⟩,j⟩
  exact ⟨d,a,fun k hk => b k (by omega),c,e,f,g,j⟩

#print axioms checkTag_sound
#print axioms fixedBounds_sound
#print axioms checkAtlas_sound
end Berstein.SemanticAtlas
