import HazelScheduledStream19
import HazelScheduledPhysical19
import HazelScheduleAvoid19
import HazelSuffixStream19
import HazelRealizedCoordinate19

/-! Recover the exact coordinate of the actual selected infinite
suffix at an arbitrary cut. A separately chosen infinite tail would
not suffice: the two full words here extend the very same canonical
arms tracked by the scheduled donor choices. -/
namespace Berstein.HazelScheduledGeometry19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelZeroGrowthPilot Berstein.HazelBranch19
open Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelProtectRecursive19 Berstein.HazelPairChunkChain19
open Berstein.HazelScheduledDuties19 Berstein.HazelScheduledPhysical19
open Berstein.HazelScheduledStream19 Berstein.HazelScheduleAvoid19
open Berstein.HazelPathStream19 Berstein.HazelSuffixStream19
open Berstein.HazelRealizedCoordinate19 HallRay.ContinuedFraction Filter
open scoped Topology
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

def fullAt {flags : Flags} {P : ScheduledPath flags}
    {w : Nat → PairWords} (h : SameAppend P w)
    (hg : ∀ n, goodDigits (w n).left ∧ goodDigits (w n).right)
    (hl : Tendsto (fun n => (w n).left.length) atTop atTop)
    (hr : Tendsto (fun n => (w n).right.length) atTop atTop)
    (n : Nat) (side : Bool) : GrowingWord where
  words m := sideWord (w n) side ++ HazelScheduledDuties19.finiteTail P n m side
  good m := append_good (by cases side; exact (hg n).1; exact (hg n).2)
    (tail_good h hg n m side)
  extendsNext m := (List.prefix_append_right_inj _).mpr (tail_prefix_next P n m side)
  growth := by
    apply tendsto_atTop.2
    intro k
    have H := tendsto_atTop.1 (tail_growth h hl hr n side) k
    filter_upwards [H] with m hm
    simp only [List.length_append]
    exact hm.trans (Nat.le_add_left _ _)

theorem same_words_stream {a b : GrowingWord} (h : ∀ n, a.words n=b.words n) :
    a.stream=b.stream := by
  funext k
  obtain ⟨n,hn⟩ := a.long_stage k
  have hm : k<(b.words n).length := by rwa [← h n]
  apply Subtype.ext
  rw [a.stream_prefix n k hn,b.stream_prefix n k hm]
  exact List.getElem_of_eq (h n) hn

theorem full_value {flags : Flags} {P : ScheduledPath flags}
    {w : Nat → PairWords} (h : SameAppend P w)
    (hg : ∀ n, goodDigits (w n).left ∧ goodDigits (w n).right)
    (hl : Tendsto (fun n => (w n).left.length) atTop atTop)
    (hr : Tendsto (fun n => (w n).right.length) atTop atTop)
    (n : Nat) (side : Bool) :
    value 0 (fullAt h hg hl hr n side).stream =
      wordImage (sideWord (w n) side) (value 0 (growingAt h hg hl hr n side).stream) := by
  let a := fullAt h hg hl hr n side
  let b := growingAt h hg hl hr n side
  have hwords : ∀ m, (suffixAt a 0).words m=b.words m := by
    intro m
    simp [suffixAt,a,b,fullAt,growingAt,HazelScheduledDuties19.finiteTail]
  have hs := same_words_stream hwords
  have ha0 : a.words 0=sideWord (w n) side := by simp [a,fullAt,HazelScheduledDuties19.finiteTail]
  have H := value_of_cut a 0
  have E : (fun k => a.stream ((a.words 0).length+k))=b.stream := by
    rw [← hs]
    funext k
    exact (suffix_stream_eq a 0 k).symm
  rw [E,ha0] at H
  exact H

theorem tail_exact_hull {flags : Flags} {P : ScheduledPath flags}
    {w : Nat → PairWords} (h : SameAppend P w)
    (hg : ∀ n, goodDigits (w n).left ∧ goodDigits (w n).right)
    (hl : Tendsto (fun n => (w n).left.length) atTop atTop)
    (hr : Tendsto (fun n => (w n).right.length) atTop atTop)
    (n : Nat) (side : Bool) :
    exactLo (source (P.row n) side)≤value 0 (growingAt h hg hl hr n side).stream ∧
      value 0 (growingAt h hg hl hr n side).stream≤exactHi (source (P.row n) side) := by
  have hi : source (P.row n) side<42 := by
    cases side
    · exact P.validLeft n
    · exact P.validRight n
  apply growing_legal_hull (growingAt h hg hl hr n side) hi
  intro m
  obtain ⟨j,hw⟩ := (pair_chain_arm (finite_chain P n m) side).hasWalk
  exact ⟨j,walk_valid_state hi hw,by simp [legal,growingAt,hw]⟩

/-- Same cut, same two physical tails, and the same target height.
This identifies the value used by the marked-height census. -/
theorem actual_cut_sum {rows : Rows} {flags : Flags} {P : ScheduledPath flags}
    {seq : Nat → Node} {w : Nat → PairWords} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs=true) (hs : ∀ n, Admissible rows (seq n))
    (hw : ∀ n, PairInv rows (seq n) (w n))
    (hp : ∀ n, PairRel rows (seq n) (seq (n+1)) (w n) (w (n+1)))
    (ha : SameAppend P w)
    (n : Nat) :
    let hg := fun k => ⟨(hw k).1,(hw k).2.1⟩
    let hl := (Berstein.HazelPath35.path_growth hs hp hw).1
    let hr := (Berstein.HazelPath35.path_growth hs hp hw).2
    3+wordImage (w n).left (value 0 (growingAt ha hg hl hr n false).stream)+
      wordImage (w n).right (value 0 (growingAt ha hg hl hr n true).stream) =
      physicalHeight rows (seq n) (w n) := by
  let hg (k : Nat) : goodDigits (w k).left ∧ goodDigits (w k).right := ⟨(hw k).1,(hw k).2.1⟩
  let hl := (Berstein.HazelPath35.path_growth hs hp hw).1
  let hr := (Berstein.HazelPath35.path_growth hs hp hw).2
  let gl := fullAt ha hg hl hr n false
  let gr := fullAt ha hg hl hr n true
  let a := value 0 gl.stream
  let b := value 0 gr.stream
  let y := physicalHeight rows (seq n) (w n)
  have hheight (m : Nat) : physicalHeight rows (seq (n+m)) (w (n+m))=y := by
    induction m with
    | zero => rfl
    | succ m ih =>
      rw [show n+(m+1)=n+m+1 by omega,← physical_step_height (hs (n+m)) (hw (n+m)) (hp (n+m)),ih]
  have H (m : Nat) : |y-(3+a+b)| ≤ 1/4^((gl.words m).length/2)+1/4^((gr.words m).length/2) := by
    let t := n+m
    let row := canonicalRow rows (seq t).id
    have hI := (canonical_states (rows:=rows) (hs t).1).1
    have hJ := (canonical_states (rows:=rows) (hs t).1).2
    have hi := endpoint_order hI
    have hj := endpoint_order hJ
    have hloI : exactLo row.i ∈ Set.Icc (0:ℝ) 1 := ⟨hi.1,hi.2.1.trans hi.2.2⟩
    have hhiI : exactHi row.i ∈ Set.Icc (0:ℝ) 1 := ⟨hi.1.trans hi.2.1,hi.2.2⟩
    have hloJ : exactLo row.j ∈ Set.Icc (0:ℝ) 1 := ⟨hj.1,hj.2.1.trans hj.2.2⟩
    have hhiJ : exactHi row.j ∈ Set.Icc (0:ℝ) 1 := ⟨hj.1.trans hj.2.1,hj.2.2⟩
    have hx := admissible_coordinate hc (hs t)
    have hy := hheight m
    unfold physicalHeight at hy
    dsimp only at hy
    have hL : gl.words m=sideWord (w t) (futureSide P n m false) :=
      (unroll_append ha n m false).symm
    have hR : gr.words m=sideWord (w t) (futureSide P n m true) :=
      (unroll_append ha n m true).symm
    have hcomp : futureSide P n m true=!(futureSide P n m false) :=
      futureSide_complement P n m false
    cases hh : futureSide P n m false
    · have eL : gl.words m=(w t).left := by simpa [sideWord,hh] using hL
      have eR : gr.words m=(w t).right := by simpa [sideWord,hcomp,hh] using hR
      have e1 := gl.approx m hloI
      have e2 := gl.approx m hhiI
      have e3 := gr.approx m hloJ
      have e4 := gr.approx m hhiJ
      rw [abs_sub_comm] at e1 e2 e3 e4
      have HH := oriented_error row.sign (L := physicalHull (w t).left row.i)
        (R := physicalHull (w t).right row.j) (x := (seq t).x)
        (e := 1/4^((gl.words m).length/2)) (f := 1/4^((gr.words m).length/2))
        (a:=a) (b:=b)
        (by simpa only [eL,physicalHull,a] using e1)
        (by simpa only [eL,physicalHull,a] using e2)
        (by simpa only [eR,physicalHull,b] using e3)
        (by simpa only [eR,physicalHull,b] using e4) hx.1 hx.2
      rw [← hy]
      convert HH using 2 <;> ring
    · have eL : gl.words m=(w t).right := by simpa [sideWord,hh] using hL
      have eR : gr.words m=(w t).left := by simpa [sideWord,hcomp,hh] using hR
      have e1 := gr.approx m hloI
      have e2 := gr.approx m hhiI
      have e3 := gl.approx m hloJ
      have e4 := gl.approx m hhiJ
      rw [abs_sub_comm] at e1 e2 e3 e4
      have HH := oriented_error row.sign (L := physicalHull (w t).left row.i)
        (R := physicalHull (w t).right row.j) (x := (seq t).x)
        (e := 1/4^((gr.words m).length/2)) (f := 1/4^((gl.words m).length/2))
        (a:=b) (b:=a)
        (by simpa only [eR,physicalHull,b] using e1)
        (by simpa only [eR,physicalHull,b] using e2)
        (by simpa only [eL,physicalHull,a] using e3)
        (by simpa only [eL,physicalHull,a] using e4) hx.1 hx.2
      rw [← hy,add_comm (1/4^((gl.words m).length/2):ℝ) (1/4^((gr.words m).length/2):ℝ)]
      convert HH using 2 <;> ring
  have hSmall (k : Nat) : |y-(3+a+b)| ≤ 2*((1/4:ℝ)^k) := by
    obtain ⟨N,hN⟩ := eventually_atTop.1 (tendsto_atTop.1 gl.growth (2*k))
    obtain ⟨M,hM⟩ := eventually_atTop.1 (tendsto_atTop.1 gr.growth (2*k))
    let m := max N M
    have A := hN m (le_max_left _ _)
    have B := hM m (le_max_right _ _)
    have e1 : k≤(gl.words m).length/2 := by omega
    have e2 : k≤(gr.words m).length/2 := by omega
    have hpow (j : Nat) (hj : k≤j) : (1:ℝ)/4^j ≤ (1/4:ℝ)^k := by
      simp only [one_div,← inv_pow]
      exact pow_le_pow_of_le_one (show (0:ℝ)≤(4:ℝ)⁻¹ by norm_num) (show (4:ℝ)⁻¹≤1 by norm_num) hj
    linarith [H m,hpow _ e1,hpow _ e2]
  have hz : Tendsto (fun k : Nat => (2:ℝ)*(1/4)^k) atTop (𝓝 0) := by
    simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (show (0:ℝ) ≤ 1/4 by norm_num)
      (show (1:ℝ)/4<1 by norm_num)).const_mul 2
  have hy0 := ge_of_tendsto hz (Eventually.of_forall hSmall)
  have hyEq := sub_eq_zero.mp (abs_eq_zero.mp (le_antisymm hy0 (abs_nonneg _)))
  have gL := full_value ha hg hl hr n false
  have gR := full_value ha hg hl hr n true
  change a=wordImage (w n).left _ at gL
  change b=wordImage (w n).right _ at gR
  change 3+wordImage (w n).left _+wordImage (w n).right _=y
  rw [← gL,← gR]
  exact hyEq.symm

#print axioms full_value
#print axioms tail_exact_hull
#print axioms actual_cut_sum
end Berstein.HazelScheduledGeometry19
