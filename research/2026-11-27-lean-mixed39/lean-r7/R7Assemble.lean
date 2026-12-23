import AtlasTransport
import SparseGrouped
import R7Entry
import R7GuardKernel

namespace Berstein.R7Assemble
open HallRay.ContinuedFraction Berstein.GraphCertificate Berstein.TernaryGraphLift
open Berstein.DirectChart Berstein.GuardCases Berstein.GuardTree Berstein.Splice20 Berstein.Pad20
open Berstein.SemanticAtlas Berstein.SuffixTransport Berstein.PeriodicLabels
open Berstein.R7Entry

def li : Nat := 33
def ri : Nat := 21
def k : Nat := 137
def rootGeom : Nat := 2067

def rawBox (I : Input) (i j : Nat) : QBounds :=
  (side I i).tails[j]?.getD default

def checkRoot (I : Input) (D : Atlas) (alive : ByteArray) : Bool :=
  decide (I.states = 62 ∧ I.bins = 281 ∧ I.types = 32 ∧ I.firstExponent = -140 ∧
    root.geometry = rootGeom ∧ rootGeom = li*I.states+ri ∧ root.bin = I.firstExponent + k) &&
  decide (rawBox I li (move I li 0).lowerId = root.leftData.1 ∧
    rawBox I li (move I li 0).upperId = root.leftData.2 ∧
    rawBox I ri (move I ri 0).lowerId = root.rightData.1 ∧
    rawBox I ri (move I ri 0).upperId = root.rightData.2) &&
  qSub root.ratioBin ⟨cutQ I k,cutQ I (k+1)⟩ &&
  decide ((side I li).parity = decide (root.arms.left.length % 2 = 1) ∧
    (side I ri).parity = decide (root.arms.right.length % 2 = 1) ∧
    ((desc D li).shape.lo ≤ shapeQ root.arms.left ∧ shapeQ root.arms.left ≤ (desc D li).shape.hi) ∧
    ((desc D ri).shape.lo ≤ shapeQ root.arms.right ∧ shapeQ root.arms.right ≤ (desc D ri).shape.hi)) &&
  checkSummary r7 (desc D li).suffix (root.arms.left.map Subtype.val) &&
  checkSummary r7 (desc D ri).suffix (root.arms.right.map Subtype.val) &&
  (List.range 26).all (fun j =>
    adopted I alive rootGeom k (j+2) &&
    decide (band I (j+2) = ⟨(j+2 : ℚ)/32,(j+3 : ℚ)/32⟩))

theorem shapeQ_cast (w : Word) : ((shapeQ w : ℚ) : ℝ) = denominatorRatio w := by
  simp only [shapeQ,denominatorRatio,Rat.cast_div,Rat.cast_natCast]

theorem wellword_intro (I : Input) (D : Atlas) (i : Nat) (w : Word)
    (bound : i < I.states)
    (d : ∀ x ∈ w, x.val ≤ 3) (a : Avoids r7 (w.map Subtype.val))
    (s : checkSummary r7 (desc D i).suffix (w.map Subtype.val) = true)
    (p : (side I i).parity = decide (w.length % 2 = 1))
    (h : (desc D i).shape.lo ≤ shapeQ w ∧ shapeQ w ≤ (desc D i).shape.hi) :
    WellWord I D r7 i w := by
  have z : (desc D i).shape.mem (shapeQ w : ℝ) := ⟨Rat.cast_le.mpr h.1,Rat.cast_le.mpr h.2⟩
  rw [shapeQ_cast] at z
  exact ⟨d,a,checkSummary_sound _ _ _ s,p,z,bound⟩

theorem entry_of_check {I : Input} {D : Atlas} {alive : ByteArray}
    (G : Good I D r7) (H : checkRoot I D alive = true)
    {x : ℝ} (hx : x ∈ Set.Icc (releaseLo : ℝ) (releaseHi : ℝ)) :
    ∃ s : RealRow I G.model alive, s.left = root.arms.left ∧ s.right = root.arms.right ∧ x ∈ s.target := by
  simp only [checkRoot,qSub,Bool.and_eq_true,decide_eq_true_eq,List.all_eq_true,List.mem_range] at H
  obtain ⟨⟨⟨⟨⟨⟨dim,raw⟩,cut⟩,wshape⟩,sl⟩,sr⟩,rows⟩ := H
  obtain ⟨ns,nb,nt,ex,g0,g1,k0⟩ := dim
  have hli : li < I.states := by simp [li,ns]
  have hri : ri < I.states := by simp [ri,ns]
  have hk : k < I.bins := by simp [k,nb]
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
  let z : Values root := ⟨_,_,_,_,Ar,Br,Cr,Dr⟩
  have ready := ready_sound r7 root root_checked
  have hw := (entry_of_release z x hx).1
  have cutlo : G.model.cuts k ≤ root.ratioBin.lo := Rat.cast_le.mpr cut.1
  have cuthi : (root.ratioBin.hi : ℝ) ≤ G.model.cuts (k+1) := Rat.cast_le.mpr cut.2
  have rv := qsub_mem (ratioQ root) root.ratioBin (decide_eq_true ready.rat)
    (ratio_sound r7 root ready z)
  change root.ratioBin.mem (Normalization.scale root.arms.right
    (G.model.raw ri (move I ri 0).lowerId) / Normalization.scale root.arms.left
    (G.model.raw li (move I li 0).lowerId)) at rv
  rw [L.header.2.1,R.header.2.1] at rv
  have ratio : scale G.model ri root.arms.right / scale G.model li root.arms.left ∈
      Set.Icc (G.model.cuts k) (G.model.cuts (k+1)) :=
    ⟨cutlo.trans rv.1,rv.2.trans cuthi⟩
  have hl := wellword_intro I D li root.arms.left hli ready.lt ready.ll sl wshape.1 wshape.2.2.1
  have hr := wellword_intro I D ri root.arms.right hri ready.rt ready.rl sr wshape.2.1 wshape.2.2.2
  have Hmono := joinAt_mono G.model li ri root.arms.left root.arms.right hl hr
  have eval (θ : ℝ) : height z θ = joinAt G.model li ri root.arms.left root.arms.right θ := rfl
  change x ∈ Set.Icc (height z (fracLo root)) (height z (fracHi root)) at hw
  rw [eval,eval] at hw
  have horder : ((fracLo root : ℚ) : ℝ) ≤ (fracHi root : ℝ) := by
    exact Rat.cast_le.mpr (frac_range r7 root ready).2.1
  obtain ⟨θ,hθ,eθ⟩ := joinAt_param G.model li ri root.arms.left root.arms.right horder hw
  let cut32 (n : Nat) : ℝ := ((n:ℝ)+2)/32
  have c1 : cut32 0 ≤ θ := by simpa [cut32,fracLo,root] using hθ.1
  have c2 : θ ≤ cut32 (25+1) := by
    have E : cut32 (25+1) = (fracHi root : ℝ) := by norm_num [cut32,fracHi,root]
    rw [E]; exact hθ.2
  obtain ⟨j,hj,jl,jr⟩ := RatioGrid.between_cuts cut32 25 θ c1 c2
  obtain ⟨ha,hband⟩ := rows j (by omega)
  have htype : j+2 < I.types := by omega
  rw [g1] at ha
  let s : RealRow I G.model alive :=
    ⟨li,ri,root.arms.left,root.arms.right,hli,hri,hl,hr,k,j+2,hk,htype,ha,ratio⟩
  refine ⟨s,rfl,rfl,?_⟩
  have jl' : ↑(band I (j+2)).lo ≤ θ := by simpa [hband,cut32] using jl
  have jr' : θ ≤ ↑(band I (j+2)).hi := by
    have E : (↑(band I (j+2)).hi : ℝ) = cut32 (j+1) := by
      rw [hband]; simp only [cut32,Rat.cast_div,Rat.cast_add,Rat.cast_natCast,Rat.cast_ofNat,Nat.cast_add,Nat.cast_one]
      ring
    rwa [E]
  exact ⟨(Hmono jl').trans eθ.le,eθ.symm.trans_le (Hmono jr')⟩

/-- Fixed R7 release, with no remaining analytic hypotheses. In a concrete
replay each displayed Boolean receipt must be obtained on the same I, D and
adopted bitmap. The large replay is not evaluated by this theorem itself. -/
theorem r7_interval_of_checks (I : Input) (D : Atlas) (alive : ByteArray)
    (hA : checkAtlas I D r7 = true) (hR : checkRoot I D alive = true)
    (hP : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (hC : ∀ g < I.states*I.states, sparseGeometry I alive g (cells g) = true) :
    Set.Icc (releaseLo : ℝ) (releaseHi : ℝ) ⊆ markovSpectrum ∩ ternaryPerronSpectrum := by
  let G := checkAtlas_sound I D r7 hA
  intro x hx
  obtain ⟨s,sl,sr,hx'⟩ := entry_of_check G hR hx
  have order (j : Nat) (hj : j < I.types) : (band I j).lo ≤ (band I j).hi := by
    have h : 0 ≤ (band I j).lo ∧ (band I j).lo ≤ (band I j).hi ∧ (band I j).hi ≤ 1 :=
      of_decide_eq_true (G.bands j hj)
    exact h.2.1
  have ne : ∀ b ∈ r7.bans, b ≠ [] := by simp [r7]
  have rev : ∀ b ∈ r7.bans, b.reverse ∈ r7.bans := by
    intro b hb
    simp [r7] at hb
    rcases hb with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel
  refine spectra_of_sparse_graph (G.transports ne) hP cells hC order s hx' ?_ ?_ false ne rev r7_seam
    (by decide +kernel) (receipts_of_totalReplay _ _ r7_guard_kernel) ?_
  · rw [sl]; decide +kernel
  · rw [sr]; decide +kernel
  · have eq : (r7.cap : ℝ) = (releaseLo : ℝ) := by norm_num [r7,releaseLo]
    rw [eq]; exact hx.1

/-- The fixed release may be replayed with either checked path format,
even if different geometry shards use different formats. -/
theorem r7_interval_of_mixed_checks (I : Input) (D : Atlas) (alive : ByteArray)
    (hA : checkAtlas I D r7 = true) (hR : checkRoot I D alive = true)
    (hP : ∀ i < I.states, SparseGraph.checkRatios (side I i) = true)
    (cells : Nat → List Cell)
    (hC : ∀ g < I.states*I.states,
      sparseGeometry I alive g (cells g) = true ∨
        SparseGrouped.checkGeometry I alive g (cells g) = true) :
    Set.Icc (releaseLo : ℝ) (releaseHi : ℝ) ⊆ markovSpectrum ∩ ternaryPerronSpectrum := by
  let G := checkAtlas_sound I D r7 hA
  intro x hx
  obtain ⟨s,sl,sr,he⟩ := entry_of_check G hR hx
  have order (j : Nat) (hj : j < I.types) : (band I j).lo ≤ (band I j).hi := by
    have h : 0 ≤ (band I j).lo ∧ (band I j).lo ≤ (band I j).hi ∧ (band I j).hi ≤ 1 :=
      of_decide_eq_true (G.bands j hj)
    exact h.2.1
  have ne : ∀ b ∈ r7.bans, b ≠ [] := by simp [r7]
  have rev : ∀ b ∈ r7.bans, b.reverse ∈ r7.bans := by
    intro b hb
    simp [r7] at hb
    rcases hb with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> decide +kernel
  have lroot : s.left.map Subtype.val = r7.leftRoot := by rw [sl]; decide +kernel
  have rroot : s.right.map Subtype.val = r7.rightRoot := by rw [sr]; decide +kernel
  have ht : (r7.cap : ℝ) ≤ x := by
    have eq : (r7.cap : ℝ) = (releaseLo : ℝ) := by norm_num [r7,releaseLo]
    rw [eq]; exact hx.1
  refine PrefixPath.spectra_of_rooted_path r7 x s.arms
    (fun c : RealRow I G.model alive => x ∈ c.target) RealRow.arms ⟨s,he,rfl⟩
    (fun c hc => c.physical hc order) ?_ lroot rroot false ne rev r7_seam (by decide +kernel)
    (receipts_of_totalReplay _ _ r7_guard_kernel) ht
  intro c hc
  have step := hC c.geometry c.gbound
  have H : ∃ t : RealRow I G.model alive, PrefixPath.Extends c.arms t.arms ∧
      PrefixPath.totalLength c.arms < PrefixPath.totalLength t.arms ∧ x ∈ t.target := by
    rcases step with ha | hb
    · exact next_of_sparse (G.transports ne) hP cells c ha hc
    · exact SparseGrouped.next_of_grouped (G.transports ne) hP cells c hb hc
  obtain ⟨d,ext,grow,h⟩ := H
  exact ⟨d,h,ext,grow⟩

#print axioms entry_of_check
#print axioms r7_interval_of_checks
#print axioms r7_interval_of_mixed_checks
end Berstein.R7Assemble
