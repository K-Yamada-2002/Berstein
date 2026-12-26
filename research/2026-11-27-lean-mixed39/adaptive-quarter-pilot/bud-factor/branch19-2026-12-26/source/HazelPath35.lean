import HazelSumRealization
import HazelMarkedWords35
import HazelSplice35
import HazelRankSum

namespace Berstein.HazelPath35
open Berstein.AdaptiveHazelPacket Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open HallRay.ContinuedFraction
open Filter
open Berstein.HazelZeroGrowthPilot
open scoped Topology
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

theorem chosen_growth_step {rows : Array (List (Nat × Nat))} {n m : Node} {w v : PairWords}
    (hn : Admissible rows n) (h : PairRel rows n m w v) (hw : PairInv rows n w) :
    PairInv rows m v ∧
      totalLength w ≤ totalLength v ∧
      (totalLength w < totalLength v ∨ nodeRank rows m < nodeRank rows n) := by
  let row := canonicalRow rows n.id
  obtain ⟨ri,rj⟩ := canonical_states (rows := rows) hn.1
  obtain ⟨hl,hr,ha,hb,hRatio,hSign⟩ := hw
  unfold PairRel at h
  obtain ⟨d,q,k,hdi,hdj,hk1,hk2,hL,hR,hgrow,hmID,hmA,hmB,hmR,hmX,hAffine,hV⟩ := h
  let wl := w.left++d.left
  let wr := w.right++d.right
  subst v
  let v : PairWords := if k<0 then ⟨wl,wr⟩ else ⟨wr,wl⟩
  have hwl := append_good hl (legal_good_digits hL)
  have hwr := append_good hr (legal_good_digits hR)
  have hposL := widthOf_pos hl ri
  have hposR := widthOf_pos hr rj
  have hwposL := widthOf_pos hwl hdi
  have hwposR := widthOf_pos hwr hdj
  have H := rowId_structure hdi hdj (actualParity_lt row d) ⟨hk1,hk2⟩
  dsimp only at H
  have hlw := word_width_update hl ri hdi hL
  have hrw := word_width_update hr rj hdj hR
  have hmID' : m.id = rowId k d.i d.j (actualParity row d) := hmID
  have hI : (canonicalRow rows m.id).i = if k<0 then d.i else d.j := by
    unfold canonicalRow
    simp only
    rw [hmID']
    exact H.2.1
  have hJ : (canonicalRow rows m.id).j = if k<0 then d.j else d.i := by
    unfold canonicalRow
    simp only
    rw [hmID']
    exact H.2.2.1
  have hra : wordImage wl.reverse 0 = wordImage d.left.reverse n.a := by
    simp only [wl,List.reverse_append,wordImage_append,ha]
  have hrb : wordImage wr.reverse 0 = wordImage d.right.reverse n.b := by
    simp only [wr,List.reverse_append,wordImage_append,hb]
  have hratio' :
      n.ratio * ((actualAxis row.j d.right d.j n.b).2-(actualAxis row.j d.right d.j n.b).1) /
        ((actualAxis row.i d.left d.i n.a).2-(actualAxis row.i d.left d.i n.a).1) =
      widthOf wr d.j / widthOf wl d.i := by
    rw [ha,hb,hRatio,← hlw,← hrw]
    change (widthOf w.right row.j/widthOf w.left row.i) *
       (widthOf wr d.j/widthOf w.right row.j)/(widthOf wl d.i/widthOf w.left row.i) = _
    have h1 : widthOf w.left row.i ≠ 0 := hposL.ne'
    have h2 : widthOf w.right row.j ≠ 0 := hposR.ne'
    have h3 : widthOf wl d.i ≠ 0 := hwposL.ne'
    field_simp [h1,h2,h3] <;> ring
  change m.ratio = (if k<0 then n.ratio*((actualAxis row.j d.right d.j n.b).2-(actualAxis row.j d.right d.j n.b).1)/((actualAxis row.i d.left d.i n.a).2-(actualAxis row.i d.left d.i n.a).1) else 1/(n.ratio*((actualAxis row.j d.right d.j n.b).2-(actualAxis row.j d.right d.j n.b).1)/((actualAxis row.i d.left d.i n.a).2-(actualAxis row.i d.left d.i n.a).1))) at hmR
  have hSign' : (canonicalRow rows m.id).sign = decide ((v.left.length+v.right.length)%2=1) := by
    have hParity : m.id/419%2 = actualParity row d := by rw [hmID']; exact H.2.2.2.1
    have hS : row.sign = decide ((w.left.length+w.right.length)%2=1) := hSign
    unfold canonicalRow
    simp only
    rw [hParity]
    unfold actualParity
    rw [hS]
    by_cases h : k<0 <;> by_cases hh : (w.left.length+w.right.length)%2=1 <;> simp [v,h,hh,wl,wr,List.length_append] <;> omega
  change PairInv rows m v ∧ _
  refine ⟨?_,?_⟩
  · unfold PairInv
    by_cases h : k<0
    · simp only [v,h,if_true,hI,hJ]
      exact ⟨hwl,hwr,by simpa [nextShapeL,h,← hra] using hmA,
        by simpa [nextShapeR,h,← hrb] using hmB,
        by rw [if_pos h] at hmR; exact hmR.trans hratio',by simpa only [v,h,if_true] using hSign'⟩
    · simp only [v,h,if_false,hI,hJ]
      refine ⟨hwr,hwl,by simpa [nextShapeL,h,← hrb] using hmA,
        by simpa [nextShapeR,h,← hra] using hmB,?_,by simpa only [v,h,if_false] using hSign'⟩
      rw [if_neg h,hratio'] at hmR
      simpa only [one_div,inv_div] using hmR
  · change totalLength w ≤ totalLength v ∧ (totalLength w < totalLength v ∨ nodeRank rows m < nodeRank rows n)
    have hlen : totalLength v = totalLength w + d.left.length+d.right.length := by
      by_cases h : k<0 <;> simp [totalLength,v,h,wl,wr] <;> omega
    refine ⟨by omega,?_⟩
    by_cases hg : 0 < d.left.length+d.right.length
    · exact Or.inl (by omega)
    · right
      have hdl : d.left = [] := List.length_eq_zero_iff.mp (by omega)
      have hdr : d.right = [] := List.length_eq_zero_iff.mp (by omega)
      have hL' : legal row.i [] d.i = true := by simpa only [hdl] using hL
      have hR' : legal row.j [] d.j = true := by simpa only [hdr] using hR
      have H := zero_pair_decreases ri rj hL' hR' (hgrow.resolve_left hg)
      unfold nodeRank
      rw [hI,hJ]
      change _ < potential row.i+potential row.j
      by_cases h : k<0
      · simpa only [h,if_true] using H
      · simp only [h,if_false]
        calc
          potential d.j + potential d.i = potential d.i + potential d.j := Nat.add_comm _ _
          _ < potential row.i + potential row.j := H

theorem path_growth {rows : Array (List (Nat × Nat))}
    {seq : Nat → Node} {w : Nat → PairWords} (hseq : ∀ n, Admissible rows (seq n))
    (hpair : ∀ n, PairRel rows (seq n) (seq (n+1)) (w n) (w (n+1)))
    (hInv : ∀ n, PairInv rows (seq n) (w n)) :
    Tendsto (fun n => (w n).left.length) atTop atTop ∧
    Tendsto (fun n => (w n).right.length) atTop atTop := by
  have hsteps (n : Nat) := (chosen_growth_step (hseq n) (hpair n) (hInv n)).2
  have htotal : Tendsto (fun n => totalLength (w n)) atTop atTop :=
    total_tendsto (fun n => totalLength (w n)) (fun n => nodeRank rows (seq n))
      (fun n => nodeRank_le rows (seq n)) hsteps
  have H := hInv
  have hi (n:Nat) := (canonical_states (rows := rows) (hseq n).1).1
  have hj (n:Nat) := (canonical_states (rows := rows) (hseq n).1).2
  have hwL (n:Nat) : widthOf (w n).left (canonicalRow rows (seq n).id).i ≤
      12*widthOf (w n).right (canonicalRow rows (seq n).id).j := by
    have h := (ratio_uniform (hseq n)).1
    have hp := widthOf_pos (H n).1 (hi n)
    rw [(H n).2.2.2.2.1] at h
    have h' := (le_div_iff₀ hp).mp h
    linarith
  have hwR (n:Nat) : widthOf (w n).right (canonicalRow rows (seq n).id).j ≤
      12*widthOf (w n).left (canonicalRow rows (seq n).id).i := by
    have h := (ratio_uniform (hseq n)).2
    have hp := widthOf_pos (H n).1 (hi n)
    rw [(H n).2.2.2.2.1] at h
    have h' := (div_le_iff₀ hp).mp h
    linarith
  obtain ⟨h1,h2⟩ := balanced_lengths (fun n => (w n).left) (fun n => (w n).right)
    (fun n => (canonicalRow rows (seq n).id).i) (fun n => (canonicalRow rows (seq n).id).j)
    (fun n => (H n).1) (fun n => (H n).2.1) hi hj htotal (by norm_num : (1:ℝ)≤12) hwL hwR
  exact ⟨h1,h2⟩
theorem sum_realized_from_path {rows : Array (List (Nat × Nat))} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true) (seq : Nat → Node) (w : Nat → PairWords)
    (hs : ∀ n, Admissible rows (seq n)) (hw : ∀ n, PairInv rows (seq n) (w n))
    (hpair : ∀ n, PairRel rows (seq n) (seq (n+1)) (w n) (w (n+1)))
    (havoid : ∀ n b, b∈Berstein.HazelGuard35.bans → ¬b <:+: (w n).left ∧ ¬b <:+: (w n).right)
    {y : ℝ} (hy : physicalHeight rows (seq 0) (w 0) = y) :
    ∃ u v : Nat → PartialQuotient,
      (∀ k, (u k).val ≤ 3) ∧ (∀ k, (v k).val ≤ 3) ∧
      (∀ k b, b ∈ Berstein.HazelGuard35.bans → ((List.range b.length).map (fun j => (u (k+j)).val)) ≠ b) ∧
      (∀ k b, b ∈ Berstein.HazelGuard35.bans → ((List.range b.length).map (fun j => (v (k+j)).val)) ≠ b) ∧
      ((List.range (w 0).left.length).map (fun k => (u k).val)) = (w 0).left ∧
      ((List.range (w 0).right.length).map (fun k => (v k).val)) = (w 0).right ∧
      3+value 0 u+value 0 v = y := by
  obtain ⟨hl,hr⟩ := path_growth hs hpair hw
  have hheight (k : Nat) : physicalHeight rows (seq k) (w k) = y := by
    induction k with
    | zero => exact hy
    | succ k ih => rw [← physical_step_height (hs k) (hw k) (hpair k),ih]
  have hp := aligned_prefix (fun n => pairRel_prefix (hpair n))
  have hg := aligned_digits (fun n => ⟨(hw n).1,(hw n).2.1⟩)
  obtain ⟨hal,har⟩ := aligned_lengths hl hr
  let gl : GrowingWord := ⟨fun n => (alignPair w n).left,fun n => (hg n).1,fun n => (hp n).1,hal⟩
  let gr : GrowingWord := ⟨fun n => (alignPair w n).right,fun n => (hg n).2,fun n => (hp n).2,har⟩
  let a := value 0 gl.stream
  let b := value 0 gr.stream
  have gp1 : gl.words 0 = (w 0).left := by simp [gl,alignPair]
  have gp2 : gr.words 0 = (w 0).right := by simp [gr,alignPair]
  have H (n : Nat) : |y-(3+a+b)| ≤ 1/4^((gl.words n).length/2)+1/4^((gr.words n).length/2) := by
    let row := canonicalRow rows (seq n).id
    have hI := (canonical_states (rows := rows) (hs n).1).1
    have hJ := (canonical_states (rows := rows) (hs n).1).2
    have hi := endpoint_order hI
    have hj := endpoint_order hJ
    have hloI : exactLo row.i ∈ Set.Icc (0:ℝ) 1 := ⟨hi.1,hi.2.1.trans hi.2.2⟩
    have hhiI : exactHi row.i ∈ Set.Icc (0:ℝ) 1 := ⟨hi.1.trans hi.2.1,hi.2.2⟩
    have hloJ : exactLo row.j ∈ Set.Icc (0:ℝ) 1 := ⟨hj.1,hj.2.1.trans hj.2.2⟩
    have hhiJ : exactHi row.j ∈ Set.Icc (0:ℝ) 1 := ⟨hj.1.trans hj.2.1,hj.2.2⟩
    have hx := admissible_coordinate hc (hs n)
    have hy := hheight n
    unfold physicalHeight at hy
    dsimp only at hy
    rcases aligned_perm w n with hp'|hp'
    · have e1 := gl.approx n hloI
      have e2 := gl.approx n hhiI
      have e3 := gr.approx n hloJ
      have e4 := gr.approx n hhiJ
      rw [abs_sub_comm] at e1 e2 e3 e4
      change |wordImage (gl.words n) (exactLo row.i)-a| ≤ _ at e1
      change |wordImage (gl.words n) (exactHi row.i)-a| ≤ _ at e2
      change |wordImage (gr.words n) (exactLo row.j)-b| ≤ _ at e3
      change |wordImage (gr.words n) (exactHi row.j)-b| ≤ _ at e4
      have HH := oriented_error row.sign (L := physicalHull (w n).left row.i)
        (R := physicalHull (w n).right row.j) (x := (seq n).x)
        (e := 1/4^((gl.words n).length/2)) (f := 1/4^((gr.words n).length/2))
        (by simpa only [gl,hp',physicalHull] using e1)
        (by simpa only [gl,hp',physicalHull] using e2)
        (by simpa only [gr,hp',physicalHull] using e3)
        (by simpa only [gr,hp',physicalHull] using e4) hx.1 hx.2
      rw [← hy]
      convert HH using 2 <;> ring
    · have e1 := gr.approx n hloI
      have e2 := gr.approx n hhiI
      have e3 := gl.approx n hloJ
      have e4 := gl.approx n hhiJ
      rw [abs_sub_comm] at e1 e2 e3 e4
      have HH := oriented_error row.sign (L := physicalHull (w n).left row.i)
        (R := physicalHull (w n).right row.j) (x := (seq n).x)
        (a := b) (b := a) (e := 1/4^((gr.words n).length/2)) (f := 1/4^((gl.words n).length/2))
        (by simpa only [gr,hp',swapPair,physicalHull,b] using e1)
        (by simpa only [gr,hp',swapPair,physicalHull,b] using e2)
        (by simpa only [gl,hp',swapPair,physicalHull,a] using e3)
        (by simpa only [gl,hp',swapPair,physicalHull,a] using e4) hx.1 hx.2
      rw [← hy]
      rw [add_comm (1/4^((gr.words n).length/2):ℝ) (1/4^((gl.words n).length/2):ℝ)] at HH
      convert HH using 2 <;> ring
  have hSmall (k : Nat) : |y-(3+a+b)| ≤ 2*((1/4:ℝ)^k) := by
    obtain ⟨N,hN⟩ := eventually_atTop.1 (tendsto_atTop.1 hal (2*k))
    obtain ⟨M,hM⟩ := eventually_atTop.1 (tendsto_atTop.1 har (2*k))
    let n := max N M
    have A := hN n (le_max_left _ _)
    have B := hM n (le_max_right _ _)
    have e1 : k ≤ (gl.words n).length/2 := by change k ≤ (alignPair w n).left.length/2; omega
    have e2 : k ≤ (gr.words n).length/2 := by change k ≤ (alignPair w n).right.length/2; omega
    have hpow (m : Nat) (hm : k≤m) : (1:ℝ)/4^m ≤ (1/4:ℝ)^k := by
      simp only [one_div,← inv_pow]
      exact pow_le_pow_of_le_one (show (0:ℝ)≤(4:ℝ)⁻¹ by norm_num) (show (4:ℝ)⁻¹≤1 by norm_num) hm
    linarith [H n,hpow _ e1,hpow _ e2]
  have hz : Tendsto (fun k : Nat => (2:ℝ)*(1/4)^k) atTop (𝓝 0) := by
    simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (show (0:ℝ) ≤ 1/4 by norm_num)
      (show (1:ℝ)/4<1 by norm_num)).const_mul 2
  have hy0 := ge_of_tendsto hz (Eventually.of_forall hSmall)
  have hyEq := sub_eq_zero.mp (abs_eq_zero.mp (le_antisymm hy0 (abs_nonneg _)))
  have pref (g : GrowingWord) (root : List Nat) (h : g.words 0=root) :
      (List.range root.length).map (fun k => (g.stream k).val) = root := by
    subst root
    apply List.ext_getElem
    · simp
    · intro i h1 h2
      simp only [List.getElem_map,List.getElem_range]
      exact g.stream_prefix 0 i h2
  have avoid (n : Nat) (b : List Nat) (hb : b ∈ Berstein.HazelGuard35.bans) :
      ¬b <:+: gl.words n ∧ ¬b <:+: gr.words n := by
    have H := havoid n b hb
    rcases aligned_perm w n with h|h
    · simpa only [gl,gr,h] using H
    · simpa only [gl,gr,h,swapPair] using And.intro H.2 H.1
  exact ⟨gl.stream,gr.stream,gl.ternary,gr.ternary,
    (fun k b hb => Berstein.HazelRankPilot.growing_no_infix gl b (fun n => (avoid n b hb).1) k),
    (fun k b hb => Berstein.HazelRankPilot.growing_no_infix gr b (fun n => (avoid n b hb).2) k),
    pref gl _ gp1,pref gr _ gp2,hyEq.symm⟩


/-- Only the existence of the explicitly constrained physical path is
left to the ranked and local-repair checks. No fixed margin beyond the
rational guard cap is required by the splice. -/
theorem both_of_path {rows : Array (List (Nat × Nat))} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true) (seq : Nat → Node) (w : Nat → PairWords)
    (hs : ∀ n, Admissible rows (seq n)) (hw : ∀ n, PairInv rows (seq n) (w n))
    (hpair : ∀ n, PairRel rows (seq n) (seq (n+1)) (w n) (w (n+1)))
    (havoid : ∀ n b, b∈Berstein.HazelGuard35.bans → ¬b <:+: (w n).left ∧ ¬b <:+: (w n).right)
    (hleft : (w 0).left=[1,1,1,1,1,1]) (hright : (w 0).right=[1,2,3,1])
    {m : Berstein.HazelGuard35.Manifest} (hg : Berstein.HazelGuard35.allGuards m=true)
    {y : ℝ} (hy : physicalHeight rows (seq 0) (w 0)=y)
    (ht : (Berstein.HazelGuard35.cap:ℝ)≤y) :
    y∈Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  obtain ⟨u,v,hu,hv,au,av,lu,lv,hheight⟩ := sum_realized_from_path hc seq w hs hw hpair havoid hy
  rw [hleft] at lu
  rw [hright] at lv
  exact ⟨Berstein.HazelMarkov35.markov_of_arms hg u v hu hv au av lu lv ht hheight,
    Berstein.RankSplice35.lagrange_of_arms hg u v hu hv au av lu lv ht hheight⟩

#print axioms chosen_growth_step
#print axioms path_growth
#print axioms sum_realized_from_path
#print axioms both_of_path
end Berstein.HazelPath35
