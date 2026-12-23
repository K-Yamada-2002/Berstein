import GuardedFamilyReceipt

namespace Berstein.SymmetricRoot
open HallRay.ContinuedFraction Berstein.GraphCertificate Berstein.TernaryGraphLift
open Berstein.DirectChart Berstein.GuardCases Berstein.GuardTree Berstein.Splice20 Berstein.Pad20
open Berstein.SemanticAtlas Berstein.SuffixTransport Berstein.PeriodicLabels Berstein.ProfilePaths
open Berstein.RootBridge Berstein.GuardedFamily Berstein.TernaryMarkovReceipt
set_option maxHeartbeats 1400000

/-- The chart proof's wide auxiliary ratio is used only for its enclosure.
When both arms are literally identical in the same atlas state, the
physical entry ratio is exactly 1, not a quotient of unrelated boxes. -/
def widen (c : Chart) : Chart := { c with ratioBin := ⟨1/25,25⟩ }

def checkSymRoot (I : Input) (D : Atlas) (alive : ByteArray) (p : Profile) (B : RootBand) : Bool :=
  let c := widen B.chart
  let l := leftIndex I B
  let r := rightIndex I B
  let k := binIndex I B
  ready p c && decide (l = r ∧ c.arms.left = c.arms.right) &&
  decide (l < I.states ∧ r < I.states ∧ k < I.bins ∧ c.hiType < I.types ∧
    c.geometry = l*I.states+r ∧ c.bin = I.firstExponent + k ∧ B.physical.lo ≤ B.physical.hi) &&
  p.leftRoot.isPrefixOf (c.arms.left.map Subtype.val) &&
  p.rightRoot.isPrefixOf (c.arms.right.map Subtype.val) &&
  qSub B.physical (inner c) &&
  decide (rawBox I l (move I l 0).lowerId = c.leftData.1 ∧
    rawBox I l (move I l 0).upperId = c.leftData.2 ∧
    rawBox I r (move I r 0).lowerId = c.rightData.1 ∧
    rawBox I r (move I r 0).upperId = c.rightData.2) &&
  qSub ⟨1,1⟩ ⟨cutQ I k,cutQ I (k+1)⟩ &&
  decide ((side I l).parity = decide (c.arms.left.length % 2 = 1) ∧
    (side I r).parity = decide (c.arms.right.length % 2 = 1) ∧
    ((desc D l).shape.lo ≤ shapeQ c.arms.left ∧ shapeQ c.arms.left ≤ (desc D l).shape.hi) ∧
    ((desc D r).shape.lo ≤ shapeQ c.arms.right ∧ shapeQ c.arms.right ≤ (desc D r).shape.hi)) &&
  checkSummary p (desc D l).suffix (c.arms.left.map Subtype.val) &&
  checkSummary p (desc D r).suffix (c.arms.right.map Subtype.val) &&
  (List.range (c.hiType-c.loType+1)).all (fun j =>
    adopted I alive c.geometry k (j+c.loType) &&
    decide (band I (j+c.loType) = ⟨((j+c.loType : ℕ) : ℚ)/32,((j+c.loType+1 : ℕ) : ℚ)/32⟩))

theorem entry_sym_root {I : Input} {D : Atlas} {alive : ByteArray} {p : Profile}
    (G : Good I D p) (B : RootBand) (H : checkSymRoot I D alive p B = true)
    {x : ℝ} (hx : B.physical.mem x) :
    ∃ s : RealRow I G.model alive,
      p.leftRoot <+: s.left.map Subtype.val ∧ p.rightRoot <+: s.right.map Subtype.val ∧ x ∈ s.target := by
  let c := widen B.chart
  let li := leftIndex I B
  let ri := rightIndex I B
  let k := binIndex I B
  simp only [checkSymRoot,qSub,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range,
    List.isPrefixOf_iff_prefix] at H
  obtain ⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨⟨readyB,sym⟩,dim⟩,pl⟩,pr⟩,phys⟩,raw⟩,cut⟩,wshape⟩,sl⟩,sr⟩,rows⟩ := H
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
  have cutlo : G.model.cuts k ≤ 1 := by
    change ((cutQ I k : ℚ) : ℝ) ≤ 1
    simpa only [Rat.cast_one] using (Rat.cast_le (K := ℝ)).mpr cut.1
  have cuthi : (1 : ℝ) ≤ G.model.cuts (k+1) := by
    change (1 : ℝ) ≤ ((cutQ I (k+1) : ℚ) : ℝ)
    simpa only [Rat.cast_one] using (Rat.cast_le (K := ℝ)).mpr cut.2
  have hl := wellword_intro I D p li c.arms.left hli ready.lt ready.ll sl wshape.1 wshape.2.2.1
  have hr := wellword_intro I D p ri c.arms.right hri ready.rt ready.rl sr wshape.2.1 wshape.2.2.2
  have sym₀ : li = ri := sym.1
  have sym₁ : c.arms.left = c.arms.right := sym.2
  have ratio_one : scale G.model ri c.arms.right / scale G.model li c.arms.left = 1 := by
    rw [← sym₀, ← sym₁]
    exact div_self (scale_pos G.model li c.arms.left).ne'
  have ratio : scale G.model ri c.arms.right / scale G.model li c.arms.left ∈
      Set.Icc (G.model.cuts k) (G.model.cuts (k+1)) := by
    rw [ratio_one]
    exact ⟨cutlo,cuthi⟩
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

def checkAnyRoot (I : Input) (D : Atlas) (alive : ByteArray) (p : Profile) (B : RootBand) : Bool :=
  checkBandRoot I D alive p B || checkSymRoot I D alive p B

theorem entry_any {I : Input} {D : Atlas} {alive : ByteArray} {p : Profile}
    (G : Good I D p) (B : RootBand) (H : checkAnyRoot I D alive p B = true)
    {x : ℝ} (hx : B.physical.mem x) :
    ∃ s : RealRow I G.model alive,
      p.leftRoot <+: s.left.map Subtype.val ∧ p.rightRoot <+: s.right.map Subtype.val ∧ x ∈ s.target := by
  rcases Bool.or_eq_true_iff.mp H with h | h
  · exact entry_of_root G B h hx
  · exact entry_sym_root G B h hx

def checkGrafts (I : Input) (D : Atlas) (alive : ByteArray) (p : Profile)
    (span : QBounds) (roots : List Graft) : Bool :=
  FiniteCover.check (fun B : Graft => ⟨B.entry.physical.lo,B.entry.physical.hi⟩)
    (fun l r : ℚ => decide (l ≤ r))
    (fun B => decide (B.profile.bans = p.bans ∧ B.profile.cap ≤ span.lo) &&
      checkAnyRoot I D alive B.profile B.entry)
    span.lo span.hi roots

def accept (I : Input) (D : Atlas) (alive : ByteArray) (P : Profile) (span : QBounds)
    (roots : List Graft) (cells : ℕ → List Cell) : Bool :=
  decide (alive.size = I.states*I.states*I.bins*I.types) &&
  checkAtlas I D P && checkGrafts I D alive P span roots &&
  (List.range I.states).all (fun i => SparseGraph.checkRatios (side I i)) &&
  (List.range (I.states*I.states)).all (fun g =>
    SparseGrouped.checkGeometry I alive g (cells g) || sparseGeometry I alive g (cells g))

theorem family_sound (I : Input) (D : Atlas) (alive : ByteArray) (P : Profile)
    (span : QBounds) (roots : List Graft) (cells : ℕ → List Cell)
    (proofs : ∀ v ∈ roots, Ready v.profile)
    (ok : accept I D alive P span roots cells = true) :
    Set.Icc (span.lo : ℝ) (span.hi : ℝ) ⊆ ternaryMarkovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  intro x hx
  simp only [accept,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range,
    Bool.or_eq_true] at ok
  rcases ok with ⟨⟨⟨⟨_,ha⟩,hr⟩,hp⟩,hc⟩
  obtain ⟨B,hb,pass,hit⟩ := FiniteCover.check_sound
    (fun B : Graft => ⟨B.entry.physical.lo,B.entry.physical.hi⟩)
    (fun l r : ℚ => decide (l≤r))
    (fun B => decide (B.profile.bans = P.bans ∧ B.profile.cap ≤ span.lo) &&
      checkAnyRoot I D alive B.profile B.entry)
    (fun q => (q:ℝ)) (fun _ _ h => Rat.cast_le.mpr (of_decide_eq_true h))
    span.lo span.hi roots hr x hx
  obtain ⟨H,hr'⟩ := Bool.and_eq_true_iff.mp pass
  have H' := of_decide_eq_true H
  let G := checkAtlas_sound I D B.profile (by rw [atlas_same_bans I D B.profile P H'.1]; exact ha)
  obtain ⟨s,l,r,mem⟩ := entry_any G B.entry hr' hit
  have order (j : ℕ) (hj : j < I.types) : (band I j).lo ≤ (band I j).hi :=
    (of_decide_eq_true (G.bands j hj)).2.1
  let A := proofs B hb
  obtain ⟨a,hd,hf,hw,ul,vr,hh⟩ :=
    realize_of_rows A (G.transports A.ne) hp cells hc order s mem l r
  exact rooted_both A a hd hf hw ul vr ((Rat.cast_le.mpr H'.2).trans hx.1) hh

#print axioms entry_sym_root
#print axioms family_sound
end Berstein.SymmetricRoot
