import TernaryGraphLift
import PrefixSpectra

namespace Berstein.TernaryGraphLift
open HallRay.ContinuedFraction Berstein.GraphCertificate
open Berstein.PrefixPath Berstein.GuardCases Berstein.Splice20 Berstein.Pad20
variable {I : Input} {p : Profile} {M : Model I p} {alive : ByteArray}

theorem next_of_vertex (tr : Transports M) (s : RealRow I M alive)
    (v : Vertex) (hv : checkVertex I alive s.geometry s.k v = true)
    (hband_order : v.band.lo ≤ v.band.hi)
    {x : ℝ}
    (hx : (x-3)/scale M s.li s.left ∈
      Set.Icc (s.nval (vertexLower I v)) (s.nval (vertexUpper I v))) :
    ∃ t : RealRow I M alive,
      Extends s.arms t.arms ∧ totalLength s.arms < totalLength t.arms ∧ x ∈ t.target := by
  have facts := checkVertex_structure I alive s.geometry s.k v hv
  simp only [s.gleft,s.gright] at facts
  obtain ⟨hp,hlo,hhi,hel,her,el0,eli,er0,eri,_,hmap,hmerged⟩ := facts
  let P := I.pairs[v.pair]?.getD default
  let e := P.left
  let f := P.right
  let L := move I s.li e
  let R := move I s.ri f
  let li := L.state.toNat
  let ri := R.state.toNat
  let u := s.left ++ M.ext e
  let w := s.right ++ M.ext f
  have hel' : e < (side I s.li).transitions.size := hel
  have her' : f < (side I s.ri).transitions.size := her
  have el0' : 0 ≤ L.state := el0
  have er0' : 0 ≤ R.state := er0
  have eli' : L.state < I.states := eli
  have eri' : R.state < I.states := eri
  have hli : li < I.states := by dsimp only [li]; omega
  have hri : ri < I.states := by dsimp only [ri]; omega
  have hu : M.ok li u := tr.extend s.li s.lbound s.left s.lok e hel' el0' hli
  have hw : M.ok ri w := tr.extend s.ri s.rbound s.right s.rok f her' er0' hri
  have eh (b : ℚ) : s.nval ⟨e,f,b⟩ = (joinAt M li ri u w b - 3)/scale M s.li s.left :=
    s.nval_step tr e f b hel' her' el0' er0' hli hri
  change _ ∈ Set.Icc (s.nval ⟨e,f,v.band.lo⟩) (s.nval ⟨e,f,v.band.hi⟩) at hx
  rw [eh,eh] at hx
  have hreal : x ∈ Set.Icc (joinAt M li ri u w v.band.lo) (joinAt M li ri u w v.band.hi) := by
    have hl := (div_le_div_iff_of_pos_right (scale_pos M s.li s.left)).mp hx.1
    have hr := (div_le_div_iff_of_pos_right (scale_pos M s.li s.left)).mp hx.2
    exact ⟨by linarith,by linarith⟩
  obtain ⟨θ,hθ,heq⟩ := joinAt_param M li ri u w (Rat.cast_le.mpr hband_order) hreal
  obtain ⟨j,hj,selected,hjθ⟩ := checkMergedBand_sound I v hmerged θ hθ
  have constant (h0 : L.constant ≠ 0) (heq : L.constant = R.constant) :
      factor M s.ri f s.right = factor M s.li e s.left := by
    rw [tr.constant s.li s.lbound s.left s.lok e hel' el0' hli h0,
      tr.constant s.ri s.rbound s.right s.rok f her' er0' hri (by rw [← heq]; exact h0),heq]
  obtain ⟨k,klo,khi,krlo,krhi⟩ := mappedBinsCheck_cover I s.k L R v hmap hlo hhi
    M.cuts M.cutMem _ _ _ s.ratio s.kbound
    (tr.box s.li s.lbound s.left s.lok e hel' el0' hli)
    (tr.box s.ri s.rbound s.right s.rok f her' er0' hri) (factor_pos M s.li e s.left) constant
  have eq : (scale M s.ri s.right / scale M s.li s.left) *
      factor M s.ri f s.right / factor M s.li e s.left = scale M ri w / scale M li u := by
    dsimp only [factor,li,ri,L,R,u,w]
    field_simp [ne_of_gt (scale_pos M s.li s.left), ne_of_gt (scale_pos M s.ri s.right),
      ne_of_gt (scale_pos M li u)]
  rw [eq] at krlo krhi
  have hm := checkVertex_destinations I alive s.geometry s.k v hv j hj selected k klo khi
  rw [s.gleft,s.gright] at hm
  let t : RealRow I M alive := ⟨li,ri,u,w,hli,hri,hu,hw,k,j,by omega,hj,hm,⟨krlo,krhi⟩⟩
  have progress := M.progress v.pair hp
  refine ⟨t,⟨List.prefix_append _ _,List.prefix_append _ _⟩,?_,?_⟩
  · change s.left.length + s.right.length < u.length + w.length
    dsimp only [u,w]
    simp only [List.length_append]
    change 0 < (M.ext e).length + (M.ext f).length at progress
    omega
  · have mono := joinAt_mono M li ri u w hu hw
    change x ∈ Set.Icc (joinAt M li ri u w (band I j).lo) (joinAt M li ri u w (band I j).hi)
    exact ⟨(mono hjθ.1).trans heq.le,heq.symm.trans_le (mono hjθ.2)⟩

/-- The word-pair geometry already carries the two actual words. No tagged
arithmetic or state-update check is replaced by trusting a row receipt. -/
theorem next_of_checked_geometry (tr : Transports M)
    (prep : ∀ i < I.states, checkPrepared (side I i) = true)
    (cells : Nat → List Cell)
    (check : ∀ g < I.states*I.states, checkGeometry I alive g (cells g) = true)
    (ordered : ∀ g < I.states*I.states, ∀ c ∈ cells g, ∀ v ∈ c.vertices, v.band.lo ≤ v.band.hi)
    (s : RealRow I M alive) {x : ℝ} (hx : x ∈ s.target) :
    ∃ t : RealRow I M alive,
      Extends s.arms t.arms ∧ totalLength s.arms < totalLength t.arms ∧ x ∈ t.target := by
  obtain ⟨c,hc,hck,hcheck⟩ := checkGeometry_cell I alive s.geometry
    (cells s.geometry) (check s.geometry s.gbound) s.k s.j s.kbound s.jbound s.adoptedRow
  have hbox := s.ratio_hull
  rw [← hck] at hbox
  have hstart := s.parent_nval hx
  obtain ⟨i,hi,hv,hcover⟩ := checkCell_coverage I alive s.geometry c
    (z M s.li s.left) (z M s.ri s.right) (scale M s.ri s.right / scale M s.li s.left)
    (by simpa only [s.gleft] using delta_sound M s.li s.lbound s.left s.lok (prep _ s.lbound))
    (by simpa only [s.gright] using delta_sound M s.ri s.rbound s.right s.rok (prep _ s.rbound))
    hbox hcheck s.j s.jbound (hck ▸ s.adoptedRow) ((x-3)/scale M s.li s.left)
    (by simpa only [RealRow.nval,s.gleft,s.gright] using hstart)
  let v := c.vertices[i]?.getD default
  have hv' : checkVertex I alive s.geometry s.k v = true := by
    simpa only [v,hck] using hv
  have hcov : (x-3)/scale M s.li s.left ∈ Set.Icc
      (s.nval (vertexLower I v)) (s.nval (vertexUpper I v)) := by
    simpa only [v,RealRow.nval,s.gleft,s.gright] using hcover
  have hmem : v ∈ c.vertices := by
    simp only [v,Array.getElem?_eq_getElem hi,Option.getD_some]
    exact Array.getElem_mem hi
  exact next_of_vertex tr s v hv' (ordered s.geometry s.gbound c hc v hmem) hcov

theorem RealRow.physical (s : RealRow I M alive) {x : ℝ} (hx : x ∈ s.target)
    (order : ∀ j < I.types, (band I j).lo ≤ (band I j).hi) :
    Physical p x s.arms := by
  obtain ⟨θ,hθ,heq⟩ := joinAt_param M s.li s.ri s.left s.right
    (Rat.cast_le.mpr (order s.j s.jbound)) hx
  have hbu := M.bandUnit s.j s.jbound
  have hθ' : θ ∈ Set.Icc (0 : ℝ) 1 :=
    ⟨(Rat.cast_nonneg.mpr hbu.1).trans hθ.1,hθ.2.trans (by exact_mod_cast hbu.2)⟩
  obtain ⟨a,ha,ea⟩ := DirectChart.mix_in_image s.left
    (M.rawUnit s.li (move I s.li 0).lowerId) (M.rawUnit s.li (move I s.li 0).upperId) hθ'
  obtain ⟨b,hb,eb⟩ := DirectChart.mix_in_image s.right
    (M.rawUnit s.ri (move I s.ri 0).lowerId) (M.rawUnit s.ri (move I s.ri 0).upperId) hθ'
  have h1 := M.cutUnit s.k (by have := s.kbound; omega)
  have h2 := M.cutUnit (s.k+1) (by have := s.kbound; omega)
  refine ⟨M.wordDigit _ _ s.lok,M.wordDigit _ _ s.rok,M.wordLegal _ _ s.lok,
    M.wordLegal _ _ s.rok,⟨_,_,M.rawUnit s.li (side I s.li).anchor,M.rawUnit s.ri (side I s.ri).anchor,
      h1.1.trans s.ratio.1,s.ratio.2.trans h2.2⟩,⟨a,b,ha,hb,?_⟩⟩
  change 3 + tailMap s.left a + tailMap s.right b = x
  rw [ea,eb]
  exact heq

/-- Generic R7/W13-type graph-to-spectrum theorem. In a concrete application
the root, all periodic-label semantics and all numerical graph receipts must
be provided. Keeping these as data-derived hypotheses prevents the trusted
mathematical bridge from depending on an unverified call to native code. -/
theorem spectra_of_checked_graph (tr : Transports M)
    (prep : ∀ i < I.states, checkPrepared (side I i) = true)
    (cells : Nat → List Cell)
    (check : ∀ g < I.states*I.states, checkGeometry I alive g (cells g) = true)
    (ordered : ∀ g < I.states*I.states, ∀ c ∈ cells g, ∀ v ∈ c.vertices, v.band.lo ≤ v.band.hi)
    (order : ∀ j < I.types, (band I j).lo ≤ (band I j).hi)
    (s : RealRow I M alive) {x : ℝ} (hx : x ∈ s.target)
    (hl : s.left.map Subtype.val = p.leftRoot) (hr : s.right.map Subtype.val = p.rightRoot)
    (long : Bool) (ne : ∀ b ∈ p.bans, b ≠ [])
    (rev : ∀ b ∈ p.bans, b.reverse ∈ p.bans)
    (seamLaw : ∀ u v, Avoids p u → Avoids p v → Avoids p (seam long u v))
    (small : (18/5 : ℚ) ≤ p.cap)
    (receipt : ∀ k : Int, k ≠ 0 → ∃ enc, replay p (regionalCase k) enc = true)
    (ht : (p.cap : ℝ) ≤ x) :
    x ∈ Berstein.markovSpectrum ∩ ternaryPerronSpectrum := by
  refine spectra_of_rooted_path p x s.arms (fun v : RealRow I M alive => x ∈ v.target)
    RealRow.arms ⟨s,hx,rfl⟩ (fun c hc => c.physical hc order) ?_ hl hr long ne rev seamLaw small receipt ht
  intro c hc
  obtain ⟨d,e,g,h⟩ := next_of_checked_geometry tr prep cells check ordered c hc
  exact ⟨d,h,e,g⟩

#print axioms next_of_vertex
#print axioms next_of_checked_geometry
#print axioms spectra_of_checked_graph
end Berstein.TernaryGraphLift
