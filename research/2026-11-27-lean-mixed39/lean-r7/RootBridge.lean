import AtlasTransport
import ProfilePaths

namespace Berstein.RootBridge
open HallRay.ContinuedFraction Berstein.GraphCertificate Berstein.TernaryGraphLift
open Berstein.DirectChart Berstein.GuardCases Berstein.GuardTree Berstein.Splice20 Berstein.Pad20
open Berstein.SemanticAtlas Berstein.SuffixTransport Berstein.PeriodicLabels Berstein.ProfilePaths

structure RootBand where
  chart : Chart
  physical : QBounds

def leftIndex (I : Input) (B : RootBand) := B.chart.geometry / I.states
def rightIndex (I : Input) (B : RootBand) := B.chart.geometry % I.states
def binIndex (I : Input) (B : RootBand) := (B.chart.bin-I.firstExponent).toNat

def rawBox (I : Input) (i j : Nat) : QBounds := (side I i).tails[j]?.getD default

def checkBandRoot (I : Input) (D : Atlas) (alive : ByteArray) (p : Profile) (B : RootBand) : Bool :=
  let c := B.chart
  let l := leftIndex I B
  let r := rightIndex I B
  let k := binIndex I B
  ready p c &&
  decide (l < I.states ∧ r < I.states ∧ k < I.bins ∧ c.hiType < I.types ∧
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
  (List.range (c.hiType-c.loType+1)).all (fun j =>
    adopted I alive c.geometry k (j+c.loType) &&
    decide (band I (j+c.loType) = ⟨((j+c.loType : ℕ) : ℚ)/32,((j+c.loType+1 : ℕ) : ℚ)/32⟩))

theorem shapeQ_cast (w : Word) : ((shapeQ w : ℚ) : ℝ) = denominatorRatio w := by
  simp only [shapeQ,denominatorRatio,Rat.cast_div,Rat.cast_natCast]

theorem wellword_intro (I : Input) (D : Atlas) (p : Profile) (i : Nat) (w : Word)
    (bound : i < I.states)
    (d : ∀ x ∈ w, x.val ≤ 3) (a : Avoids p (w.map Subtype.val))
    (s : checkSummary p (desc D i).suffix (w.map Subtype.val) = true)
    (par : (side I i).parity = decide (w.length % 2 = 1))
    (h : (desc D i).shape.lo ≤ shapeQ w ∧ shapeQ w ≤ (desc D i).shape.hi) :
    WellWord I D p i w := by
  have z : (desc D i).shape.mem (shapeQ w : ℝ) := ⟨Rat.cast_le.mpr h.1,Rat.cast_le.mpr h.2⟩
  rw [shapeQ_cast] at z
  exact ⟨d,a,checkSummary_sound _ _ _ s,par,z,bound⟩

theorem entry_of_root {I : Input} {D : Atlas} {alive : ByteArray} {p : Profile}
    (G : Good I D p) (B : RootBand) (H : checkBandRoot I D alive p B = true)
    {x : ℝ} (hx : B.physical.mem x) :
    ∃ s : RealRow I G.model alive,
      p.leftRoot <+: s.left.map Subtype.val ∧ p.rightRoot <+: s.right.map Subtype.val ∧ x ∈ s.target := by
  let c := B.chart
  let li := leftIndex I B
  let ri := rightIndex I B
  let k := binIndex I B
  simp only [checkBandRoot,qSub,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range,
    List.isPrefixOf_iff_prefix] at H
  obtain ⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨readyB,dim⟩,pl⟩,pr⟩,phys⟩,raw⟩,cut⟩,wshape⟩,sl⟩,sr⟩,rows⟩ := H
  obtain ⟨hli,hri,hk,hTy,g1,_,_⟩ := dim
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
  let cut32 (n : Nat) : ℝ := ((n+c.loType : ℕ):ℝ)/32
  let last := c.hiType-c.loType
  have order := ready.types.1
  have E : ((last+1)+c.loType : ℕ) = c.hiType+1 := by dsimp [last]; omega
  have c1 : cut32 0 ≤ θ := by simpa [cut32,fracLo] using hθ.1
  have c2 : θ ≤ cut32 (last+1) := by
    unfold cut32
    rw [E]
    simpa [fracHi,Nat.cast_add] using hθ.2
  obtain ⟨j,hj,jl,jr⟩ := RatioGrid.between_cuts cut32 last θ c1 c2
  have eLast : last+c.loType = c.hiType := Nat.sub_add_cancel order
  have hj' : j+c.loType ≤ c.hiType := eLast ▸ Nat.add_le_add_right hj c.loType
  have hJ : j+c.loType < I.types := hj'.trans_lt hTy
  obtain ⟨ha,hband⟩ := rows j (Nat.lt_succ_of_le hj)
  change band I (j+c.loType) = ⟨((j+c.loType : ℕ) : ℚ)/32,((j+c.loType+1 : ℕ) : ℚ)/32⟩ at hband
  rw [g1] at ha
  let s : RealRow I G.model alive :=
    ⟨li,ri,c.arms.left,c.arms.right,hli,hri,hl,hr,k,j+c.loType,hk,hJ,ha,ratio⟩
  refine ⟨s,pl,pr,?_⟩
  have jl' : ↑(band I (j+c.loType)).lo ≤ θ := by simpa [hband,cut32] using jl
  have jr' : θ ≤ ↑(band I (j+c.loType)).hi := by
    calc
      θ ≤ cut32 (j+1) := jr
      _ = (↑(band I (j+c.loType)).hi : ℝ) := by
        rw [hband]
        simp only [cut32]
        push_cast
        ring
  exact ⟨(Hmono jl').trans eθ.le,eθ.symm.trans_le (Hmono jr')⟩

def checkRoots (I : Input) (D : Atlas) (alive : ByteArray) (p : Profile)
    (interval : QBounds) (roots : List RootBand) : Bool :=
  FiniteCover.check (fun B : RootBand => ⟨B.physical.lo,B.physical.hi⟩)
    (fun l r : ℚ => decide (l≤r)) (checkBandRoot I D alive p) interval.lo interval.hi roots

theorem entry_of_roots {I : Input} {D : Atlas} {alive : ByteArray} {p : Profile}
    (G : Good I D p) (interval : QBounds) (roots : List RootBand)
    (H : checkRoots I D alive p interval roots = true)
    {x : ℝ} (hx : interval.mem x) :
    ∃ s : RealRow I G.model alive,
      p.leftRoot <+: s.left.map Subtype.val ∧ p.rightRoot <+: s.right.map Subtype.val ∧ x ∈ s.target := by
  obtain ⟨B,_,hb,hm⟩ := FiniteCover.check_sound
    (fun B : RootBand => ⟨B.physical.lo,B.physical.hi⟩)
    (fun l r : ℚ => decide (l≤r)) (checkBandRoot I D alive p)
    (fun q => (q:ℝ)) (fun _ _ h => Rat.cast_le.mpr (of_decide_eq_true h))
    interval.lo interval.hi roots H x hx
  exact entry_of_root G B hb hm

#print axioms entry_of_root
#print axioms entry_of_roots
end Berstein.RootBridge
