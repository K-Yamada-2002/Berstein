import GuardedFamilyReceipt
import RootBridge

namespace Berstein.TernaryAnnulus.WideRoot
open HallRay.ContinuedFraction Berstein.GraphCertificate Berstein.TernaryGraphLift
open Berstein.DirectChart Berstein.GuardCases Berstein.GuardTree Berstein.Splice20 Berstein.Pad20
open Berstein.SemanticAtlas Berstein.SuffixTransport Berstein.PeriodicLabels Berstein.ProfilePaths
open Berstein.RootBridge Berstein.GuardedFamily Berstein.TernaryMarkovReceipt

/-- Old length-four types overlap; a 2/32-wide chart is one adopted type,
not two adopted atoms as in the later graph format. -/
structure WideGraft where
  root : RootBand
  types : List ℕ

def checkWideRoot (I : Input) (D : Atlas) (alive : ByteArray) (p : Profile) (B : RootBand) (J : List ℕ) : Bool :=
  let c := B.chart
  let l := leftIndex I B
  let r := rightIndex I B
  let k := binIndex I B
  ready p c &&
  decide (l < I.states ∧ r < I.states ∧ k < I.bins ∧
    c.geometry = l*I.states+r ∧ c.bin = I.firstExponent + k ∧ B.physical.lo ≤ B.physical.hi) &&
  p.leftRoot.isPrefixOf (c.arms.left.map Subtype.val) &&
  p.rightRoot.isPrefixOf (c.arms.right.map Subtype.val) &&
  qSub B.physical (inner c) &&
  decide (rawBox I l (move I l 0).lowerId = c.leftData.1 ∧
    rawBox I l (move I l 0).upperId = c.leftData.2 ∧
    rawBox I r (move I r 0).lowerId = c.rightData.1 ∧
    rawBox I r (move I r 0).upperId = c.rightData.2) &&
  qSub c.ratioBin ⟨cutQ I k,cutQ I (k+1)⟩ &&
  decide ((side I l).parity = decide (c.arms.left.length % 2 = 1) ∧
    (side I r).parity = decide (c.arms.right.length % 2 = 1) ∧
    ((desc D l).shape.lo ≤ shapeQ c.arms.left ∧ shapeQ c.arms.left ≤ (desc D l).shape.hi) ∧
    ((desc D r).shape.lo ≤ shapeQ c.arms.right ∧ shapeQ c.arms.right ≤ (desc D r).shape.hi)) &&
  checkSummary p (desc D l).suffix (c.arms.left.map Subtype.val) &&
  checkSummary p (desc D r).suffix (c.arms.right.map Subtype.val) &&
  FiniteCover.check (fun j : ℕ => ⟨(band I j).lo,(band I j).hi⟩)
    (fun l r : ℚ => decide (l ≤ r))
    (fun j => decide (j < I.types) && adopted I alive c.geometry k j)
    (fracLo c) (fracHi c) J

theorem wide_entry {I : Input} {D : Atlas} {alive : ByteArray} {p : Profile}
    (G : Good I D p) (B : RootBand) (J : List ℕ) (H : checkWideRoot I D alive p B J = true)
    {x : ℝ} (hx : B.physical.mem x) :
    ∃ s : RealRow I G.model alive,
      p.leftRoot <+: s.left.map Subtype.val ∧ p.rightRoot <+: s.right.map Subtype.val ∧ x ∈ s.target := by
  let c := B.chart
  let li := leftIndex I B
  let ri := rightIndex I B
  let k := binIndex I B
  simp only [checkWideRoot,qSub,Bool.and_eq_true,decide_eq_true_eq,
    List.isPrefixOf_iff_prefix] at H
  obtain ⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨readyB,dim⟩,pl⟩,pr⟩,phys⟩,raw⟩,cut⟩,wshape⟩,sl⟩,sr⟩,bandsCover⟩ := H
  obtain ⟨hli,hri,hk,g1,_,_⟩ := dim
  have L := G.side_facts li hli
  have R := G.side_facts ri hri
  have hL : (move I li 0).lowerId < (side I li).tails.size := by rw [L.header.2.1]; exact L.header.1
  have hR : (move I ri 0).lowerId < (side I ri).tails.size := by rw [R.header.2.1]; exact R.header.1
  have Ar := G.model.rawMem li hli _ hL
  have Br := G.model.rawMem li hli _ L.header.2.2.1
  have Cr := G.model.rawMem ri hri _ hR
  have Dr := G.model.rawMem ri hri _ R.header.2.2.1
  change (rawBox I _ _).mem _ at Ar Br Cr Dr
  rw [raw.1] at Ar
  rw [raw.2.1] at Br
  rw [raw.2.2.1] at Cr
  rw [raw.2.2.2] at Dr
  let z : Values c := ⟨_,_,_,_,Ar,Br,Cr,Dr⟩
  have ready := ready_sound p c readyB
  have hw := inner_sound p c ready z
    ⟨(Rat.cast_le.mpr phys.1).trans hx.1,hx.2.trans (Rat.cast_le.mpr phys.2)⟩
  have cutlo : G.model.cuts k ≤ c.ratioBin.lo := Rat.cast_le.mpr cut.1
  have cuthi : (c.ratioBin.hi : ℝ) ≤ G.model.cuts (k+1) := Rat.cast_le.mpr cut.2
  have rv := qsub_mem (ratioQ c) c.ratioBin (decide_eq_true ready.rat)
    (ratio_sound p c ready z)
  change c.ratioBin.mem (Normalization.scale c.arms.right
    (G.model.raw ri (move I ri 0).lowerId) / Normalization.scale c.arms.left
    (G.model.raw li (move I li 0).lowerId)) at rv
  rw [L.header.2.1,R.header.2.1] at rv
  have ratio : scale G.model ri c.arms.right / scale G.model li c.arms.left ∈
      Set.Icc (G.model.cuts k) (G.model.cuts (k+1)) :=
    ⟨cutlo.trans rv.1,rv.2.trans cuthi⟩
  have hl := wellword_intro I D p li c.arms.left hli ready.lt ready.ll sl wshape.1 wshape.2.2.1
  have hr := wellword_intro I D p ri c.arms.right hri ready.rt ready.rl sr wshape.2.1 wshape.2.2.2
  have Hmono := joinAt_mono G.model li ri c.arms.left c.arms.right hl hr
  have eval (θ : ℝ) : height z θ = joinAt G.model li ri c.arms.left c.arms.right θ := rfl
  change x ∈ Set.Icc (height z (fracLo c)) (height z (fracHi c)) at hw
  rw [eval,eval] at hw
  obtain ⟨θ,hθ,eθ⟩ := joinAt_param G.model li ri c.arms.left c.arms.right
    (Rat.cast_le.mpr (frac_range p c ready).2.1) hw
  obtain ⟨j,_,ha,hj⟩ := FiniteCover.check_sound
    (fun j : ℕ => ⟨(band I j).lo,(band I j).hi⟩)
    (fun l r : ℚ => decide (l ≤ r))
    (fun j => decide (j < I.types) && adopted I alive c.geometry k j)
    (fun q => (q:ℝ)) (fun _ _ h => Rat.cast_le.mpr (of_decide_eq_true h))
    (fracLo c) (fracHi c) J bandsCover θ hθ
  obtain ⟨jok,active⟩ := Bool.and_eq_true_iff.mp ha
  rw [g1] at active
  let s : RealRow I G.model alive :=
    ⟨li,ri,c.arms.left,c.arms.right,hli,hri,hl,hr,k,j,hk,of_decide_eq_true jok,active,ratio⟩
  exact ⟨s,pl,pr,(Hmono hj.1).trans eθ.le,eθ.symm.trans_le (Hmono hj.2)⟩


def coveredWide (I : Input) (D : Atlas) (alive : ByteArray) (p : Profile)
    (span : QBounds) (roots : List WideGraft) : Bool :=
  FiniteCover.check (fun B : WideGraft => ⟨B.root.physical.lo,B.root.physical.hi⟩)
    (fun l r : ℚ => decide (l ≤ r))
    (fun B => checkWideRoot I D alive p B.root B.types) span.lo span.hi roots

theorem wide_family_sound (I : Input) (D : Atlas) (alive : ByteArray) (p : Profile)
    (A : Ready p) (span : QBounds) (roots : List WideGraft) (cells : ℕ → List Cell)
    (ha : checkAtlas I D p = true)
    (hr : coveredWide I D alive p span roots = true)
    (hc : ∀ g < I.states*I.states, SparseGrouped.checkGeometry I alive g (cells g) = true)
    (prep : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cap : p.cap ≤ span.lo) :
    Set.Icc (span.lo : ℝ) (span.hi : ℝ) ⊆ ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro x hx
  have G := checkAtlas_sound I D p ha
  obtain ⟨B,_,hb,hm⟩ := FiniteCover.check_sound
    (fun B : WideGraft => ⟨B.root.physical.lo,B.root.physical.hi⟩)
    (fun l r : ℚ => decide (l ≤ r))
    (fun B => checkWideRoot I D alive p B.root B.types)
    (fun q => (q:ℝ)) (fun _ _ h => Rat.cast_le.mpr (of_decide_eq_true h))
    span.lo span.hi roots hr x hx
  obtain ⟨s,l,r,mem⟩ := wide_entry G B.root B.types hb hm
  have order (j : ℕ) (hj : j < I.types) : (band I j).lo ≤ (band I j).hi :=
    (of_decide_eq_true (G.bands j hj)).2.1
  obtain ⟨a,hd,hf,hw,ul,vr,hh⟩ :=
    realize_of_rows A (G.transports A.ne) prep cells (fun g hg => .inl (hc g hg)) order s mem l r
  exact rooted_both A a hd hf hw ul vr ((Rat.cast_le.mpr cap).trans hx.1) hh

#print axioms wide_family_sound
end Berstein.TernaryAnnulus.WideRoot
