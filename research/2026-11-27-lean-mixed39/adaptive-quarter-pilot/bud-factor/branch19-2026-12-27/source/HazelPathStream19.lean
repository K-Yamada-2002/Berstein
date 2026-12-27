import HazelPath35

/-! First realize the actual infinite continued-fraction arms, without
assuming the marked words are avoided. This removes the circularity of
using the eventual height/width necessity to prove word avoidance.
The path itself must still be supplied by the globally corrected policy. -/
namespace Berstein.HazelPathStream19
open Berstein.AdaptiveHazelPacket Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelPath35
open HallRay.ContinuedFraction
open Filter
open Berstein.HazelZeroGrowthPilot
open scoped Topology
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

theorem growing_realization {rows : Array (List (Nat × Nat))} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true) (seq : Nat → Node) (w : Nat → PairWords)
    (hs : ∀ n, Admissible rows (seq n)) (hw : ∀ n, PairInv rows (seq n) (w n))
    (hpair : ∀ n, PairRel rows (seq n) (seq (n+1)) (w n) (w (n+1)))
    {y : ℝ} (hy : physicalHeight rows (seq 0) (w 0) = y) :
    ∃ gl gr : GrowingWord,
      (∀ n, gl.words n=(alignPair w n).left) ∧
      (∀ n, gr.words n=(alignPair w n).right) ∧
      3+value 0 gl.stream+value 0 gr.stream = y := by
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
  exact ⟨gl,gr,fun _ => rfl,fun _ => rfl,hyEq.symm⟩

/-- Exact chart hull membership of the realized infinite tail. Only
finite legal prefixes of unbounded length are needed. No hypothesis
that one specific infinite extremal continuation is used. -/
theorem growing_legal_hull (g : GrowingWord) {i : Nat} (hi : i<42)
    (hlegal : ∀ n, ∃ j<42, legal i (g.words n) j=true) :
    exactLo i≤value 0 g.stream ∧ value 0 g.stream≤exactHi i := by
  let v := value 0 g.stream
  have H (k : Nat) : exactLo i-(1/4:ℝ)^k≤v ∧ v≤exactHi i+(1/4:ℝ)^k := by
    obtain ⟨N,hN⟩ := eventually_atTop.1 (tendsto_atTop.1 g.growth (2*k))
    have hlen := hN N le_rfl
    obtain ⟨j,hj,hle⟩ := hlegal N
    have hj0 := endpoint_order hj
    have hx : exactLo j ∈ Set.Icc (0:ℝ) 1 := ⟨hj0.1,hj0.2.1.trans hj0.2.2⟩
    have hHull := legal_word_hull hi hle (x:=exactLo j) ⟨le_rfl,hj0.2.1⟩
    have hApprox := g.approx N hx
    have hpow : (1:ℝ)/4^((g.words N).length/2)≤(1/4:ℝ)^k := by
      simp only [one_div,← inv_pow]
      exact pow_le_pow_of_le_one (show (0:ℝ)≤(4:ℝ)⁻¹ by norm_num)
        (show (4:ℝ)⁻¹≤1 by norm_num) (by omega)
    have he := abs_le.mp hApprox
    change exactLo i-(1/4:ℝ)^k≤v ∧ v≤exactHi i+(1/4:ℝ)^k
    dsimp [v]
    constructor <;> linarith [hHull.1,hHull.2,he.1,he.2,hpow]
  have hz : Tendsto (fun k : Nat => (1/4:ℝ)^k) atTop (𝓝 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num)
  have hL : Tendsto (fun k : Nat => exactLo i-(1/4:ℝ)^k) atTop (𝓝 (exactLo i)) := by
    simpa using tendsto_const_nhds.sub hz
  have hU : Tendsto (fun k : Nat => exactHi i+(1/4:ℝ)^k) atTop (𝓝 (exactHi i)) := by
    simpa using tendsto_const_nhds.add hz
  exact ⟨le_of_tendsto hL (Eventually.of_forall (fun k => (H k).1)),
    ge_of_tendsto hU (Eventually.of_forall (fun k => (H k).2))⟩

#print axioms growing_realization
#print axioms growing_legal_hull
end Berstein.HazelPathStream19
