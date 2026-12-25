import HazelRankControlledPath
import HazelSumRealization

/-! Realize the target by the ranked physical path and retain its
new directional forbidden-period condition in the actual infinite
arms. The later radius-34 guard and splice are separate. -/
namespace Berstein.HazelRankPilot
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveWidthGeometry Berstein.AdaptiveBudCoverTree
open Berstein.HazelPeriodPilot HallRay.ContinuedFraction
open Filter
open scoped Topology
set_option maxHeartbeats 8000000
set_option maxRecDepth 50000

theorem growing_no_infix (g : GrowingWord) (b : List Nat)
    (hban : ∀ n, ¬b <:+: g.words n) :
    ∀ k, ((List.range b.length).map (fun j => (g.stream (k+j)).val)) ≠ b := by
  intro k h
  obtain ⟨n,hn⟩ := g.long_stage (k+b.length)
  have H : ((g.words n).drop k).take b.length = b := by
    rw [← h]
    apply List.ext_getElem
    · simp; omega
    · intro j h1 h2
      simp only [List.getElem_take,List.getElem_drop,List.getElem_map,List.getElem_range]
      exact (g.stream_prefix n (k+j) (by simp at h1; omega)).symm
  have hInf : ((g.words n).drop k).take b.length <:+: g.words n := by
    exact ⟨(g.words n).take k,((g.words n).drop k).drop b.length,by
      rw [List.append_assoc,List.take_append_drop,List.take_append_drop]⟩
  rw [H] at hInf
  exact hban n hInf

theorem ranked_sum_realized {rows : Rows} {certs : Array (CoverTree TraceDonor)}
    {p : RankPack} {bounds : Array Rat}
    (hc : checkAll rows certs = true)
    (hpack : packCheck p rows = true) (htrees : AllFirstTrees p rows)
    (hg : geometryCheck = true) (he : exitReachCheck = true)
    (hupper : startUpperCheck bounds = true) (hglobal : globalStartCheck bounds = true)
    (hstarts : rankStartCheck bounds p rows = true)
    (n : Node) (w0 : PairWords) (hn : Admissible rows n) (hInv : PairInv rows n w0)
    (hLegal : AnyLegal w0.left (canonicalRow rows n.id).i ∧
      AnyLegal w0.right (canonicalRow rows n.id).j)
    (hleft : w0.left=[1,1,1,1,1,1]) (hright : w0.right=[1,2,3,1])
    (hphase : monitored (canonicalRow rows n.id).j = true ∧ phase (canonicalRow rows n.id).j = 3)
    {y : ℝ} (hy : physicalHeight rows n w0 = y) :
    ∃ u v : Nat → PartialQuotient,
      (∀ k, (u k).val ≤ 3) ∧ (∀ k, (v k).val ≤ 3) ∧
      (∀ k b, b ∈ bans → ((List.range b.length).map (fun j => (u (k+j)).val)) ≠ b) ∧
      (∀ k b, b ∈ bans → ((List.range b.length).map (fun j => (v (k+j)).val)) ≠ b) ∧
      ((List.range w0.left.length).map (fun k => (u k).val)) = w0.left ∧
      ((List.range w0.right.length).map (fun k => (v k).val)) = w0.right ∧
      (∀ k, (List.range 20).map (fun j => (u (k+j)).val) ≠ cycleWord 0 20) ∧
      (∀ k, (List.range 20).map (fun j => (v (k+j)).val) ≠ cycleWord 0 20) ∧
      3+value 0 u+value 0 v = y := by
  obtain ⟨hrank,hfull⟩ := pack_rank_sound hpack htrees
  have hpackStep := (Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp hpack).1).2
  obtain ⟨n0,hEq,hn0⟩ := choose_reset_rank hn (by decide : 0<13) hfull
  obtain ⟨seq,hseq,hs,hrel⟩ := infinite_least_rank hc hrank hfull (by decide) hn0
  have hs0 : (seq 0).node=n := by rw [hseq,hEq]
  have hsad (k : Nat) := (hs k).1.1
  have hInv' : PairInv rows (seq 0).node w0 := by rwa [hs0]
  obtain ⟨w,c,h0,hw,hsteps,hl,hr⟩ := bounded_physical_growth hsad hrel hInv'
  have hpair (k : Nat) := (hsteps k).2.1
  have hchoice (k : Nat) := (hsteps k).1
  have hword (k : Nat) := (hsteps k).2.2
  have hheight (k : Nat) : physicalHeight rows (seq k).node (w k) = y := by
    induction k with
    | zero => rw [hs0,h0]; exact hy
    | succ k ih => rw [← physical_step_height (hsad k) (hw k) (hpair k),ih]
  have hdigits (k : Nat) : goodDigits (w k).left ∧ goodDigits (w k).right :=
    ⟨(hw k).1,(hw k).2.1⟩
  have hp (side : Bool) (k : Nat) : armWord w c side k <+: armWord w c side (k+1) :=
    ⟨appendedArm (c k).donor (physicalFlip c k) side, (physical_arm_append hword k side).symm⟩
  have hal := physical_arm_growth (c:=c) hl hr false
  have har := physical_arm_growth (c:=c) hl hr true
  let gl : GrowingWord := ⟨armWord w c false,fun k => physical_arm_digits hdigits k false,hp false,hal⟩
  let gr : GrowingWord := ⟨armWord w c true,fun k => physical_arm_digits hdigits k true,hp true,har⟩
  let a := value 0 gl.stream
  let b := value 0 gr.stream
  have gp1 : gl.words 0 = w0.left := by simp [gl,armWord,physicalPair,physicalFlip,h0]
  have gp2 : gr.words 0 = w0.right := by simp [gr,armWord,physicalPair,physicalFlip,h0]
  have H (n : Nat) : |y-(3+a+b)| ≤ 1/4^((gl.words n).length/2)+1/4^((gr.words n).length/2) := by
    let row := canonicalRow rows (seq n).node.id
    have hI := (canonical_states (rows := rows) (hsad n).1).1
    have hJ := (canonical_states (rows := rows) (hsad n).1).2
    have hi := endpoint_order hI
    have hj := endpoint_order hJ
    have hloI : exactLo row.i ∈ Set.Icc (0:ℝ) 1 := ⟨hi.1,hi.2.1.trans hi.2.2⟩
    have hhiI : exactHi row.i ∈ Set.Icc (0:ℝ) 1 := ⟨hi.1.trans hi.2.1,hi.2.2⟩
    have hloJ : exactLo row.j ∈ Set.Icc (0:ℝ) 1 := ⟨hj.1,hj.2.1.trans hj.2.2⟩
    have hhiJ : exactHi row.j ∈ Set.Icc (0:ℝ) 1 := ⟨hj.1.trans hj.2.1,hj.2.2⟩
    have hx := admissible_coordinate hc (hsad n)
    have hy := hheight n
    unfold physicalHeight at hy
    dsimp only at hy
    rcases physical_pair_perm w c n with hp'|hp'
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
        (R := physicalHull (w n).right row.j) (x := (seq n).node.x)
        (e := 1/4^((gl.words n).length/2)) (f := 1/4^((gr.words n).length/2))
        (by simpa only [gl,armWord,hp',physicalHull,Bool.false_eq_true,if_false,if_true,eq_self] using e1)
        (by simpa only [gl,armWord,hp',physicalHull,Bool.false_eq_true,if_false,if_true,eq_self] using e2)
        (by simpa only [gr,armWord,hp',physicalHull,Bool.false_eq_true,if_false,if_true,eq_self] using e3)
        (by simpa only [gr,armWord,hp',physicalHull,Bool.false_eq_true,if_false,if_true,eq_self] using e4) hx.1 hx.2
      rw [← hy]
      convert HH using 2 <;> ring
    · have e1 := gr.approx n hloI
      have e2 := gr.approx n hhiI
      have e3 := gl.approx n hloJ
      have e4 := gl.approx n hhiJ
      rw [abs_sub_comm] at e1 e2 e3 e4
      have HH := oriented_error row.sign (L := physicalHull (w n).left row.i)
        (R := physicalHull (w n).right row.j) (x := (seq n).node.x)
        (a := b) (b := a) (e := 1/4^((gr.words n).length/2)) (f := 1/4^((gl.words n).length/2))
        (by simpa only [gr,armWord,hp',swapPair,physicalHull,b,Bool.false_eq_true,if_false,if_true,eq_self] using e1)
        (by simpa only [gr,armWord,hp',swapPair,physicalHull,b,Bool.false_eq_true,if_false,if_true,eq_self] using e2)
        (by simpa only [gl,armWord,hp',swapPair,physicalHull,a,Bool.false_eq_true,if_false,if_true,eq_self] using e3)
        (by simpa only [gl,armWord,hp',swapPair,physicalHull,a,Bool.false_eq_true,if_false,if_true,eq_self] using e4) hx.1 hx.2
      rw [← hy]
      rw [add_comm (1/4^((gr.words n).length/2):ℝ) (1/4^((gl.words n).length/2):ℝ)] at HH
      convert HH using 2 <;> ring
  have hSmall (k : Nat) : |y-(3+a+b)| ≤ 2*((1/4:ℝ)^k) := by
    obtain ⟨N,hN⟩ := eventually_atTop.1 (tendsto_atTop.1 hal (2*k))
    obtain ⟨M,hM⟩ := eventually_atTop.1 (tendsto_atTop.1 har (2*k))
    let n := max N M
    have A := hN n (le_max_left _ _)
    have B := hM n (le_max_right _ _)
    have e1 : k ≤ (gl.words n).length/2 := by change k ≤ (armWord w c false n).length/2; omega
    have e2 : k ≤ (gr.words n).length/2 := by change k ≤ (armWord w c true n).length/2; omega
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
  have hlegal := accumulated_legal_from (seq:=fun n => (seq n).node)
    (by rwa [hs0,h0]) hpair
  have avoid (n : Nat) (b : List Nat) (hb : b ∈ bans) :
      ¬b <:+: gl.words n ∧ ¬b <:+: gr.words n := by
    have hL := anyLegal_no_ban (hlegal n).1 hb
    have hR := anyLegal_no_ban (hlegal n).2 hb
    rcases physical_pair_perm w c n with h|h
    · simpa only [gl,gr,armWord,h,Bool.false_eq_true,if_false,if_true,eq_self] using And.intro hL hR
    · simpa only [gl,gr,armWord,h,swapPair,Bool.false_eq_true,if_false,if_true,eq_self] using And.intro hR hL
  refine ⟨gl.stream,gr.stream,gl.ternary,gr.ternary,
    gl.no_banned_stream (fun n b hb => (avoid n b hb).1),
    gr.no_banned_stream (fun n b hb => (avoid n b hb).2),
    pref gl _ gp1,pref gr _ gp2,?_,?_,hyEq.symm⟩
  · simpa [cycleWord_length] using growing_no_infix gl (cycleWord 0 20)
      (fun n => controlled_path_avoids hg he hupper hglobal hstarts hpackStep
        seq w c hs hchoice hword false (by simpa [armWord,physicalPair,physicalFlip,h0,hs0,physicalState,Bool.xor] using hLegal.1)
        (Or.inl (by simp [armWord,physicalPair,physicalFlip,h0,hleft])) n)
  · simpa [cycleWord_length] using growing_no_infix gr (cycleWord 0 20)
      (fun n => controlled_path_avoids hg he hupper hglobal hstarts hpackStep
        seq w c hs hchoice hword true (by simpa [armWord,physicalPair,physicalFlip,h0,hs0,physicalState,Bool.xor] using hLegal.2)
        (Or.inr ⟨by simp [armWord,physicalPair,physicalFlip,h0,hright],
          by simpa [physicalFlip,hs0,physicalState,Bool.xor] using hphase.1,
          by simpa [physicalFlip,hs0,physicalState,Bool.xor] using hphase.2⟩) n)

#print axioms ranked_sum_realized
end Berstein.HazelRankPilot
