import AdaptiveBudLanguageConcat

namespace Berstein.AdaptiveBudTraceCheck
open Berstein.AdaptiveBudPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.AdaptiveWidthGeometry
open HallRay.ContinuedFraction
open Filter
open scoped Topology

theorem admissible_coordinate {rows : Array (List (Nat × Nat))} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true) {n : Node} (hn : Admissible rows n) :
    0 ≤ n.x ∧ n.x ≤ 1 := by
  obtain ⟨p,hp,hx⟩ := hn.2.2
  have hvalid : validRows rows = true := by
    unfold checkAll at hc
    simp only [Bool.and_eq_true,decide_eq_true_eq] at hc
    exact hc.1.2
  unfold canonicalNeed at hp
  obtain ⟨q,hq,rfl⟩ := List.mem_map.mp hp
  have hq' := validRows_sound (row := canonicalRow rows n.id) hvalid n.id q hq
  have hh : (q.2:ℝ) ≤ 36 := by exact_mod_cast hq'.2
  unfold Contains at hx
  simp only [Rat.cast_div,Rat.cast_natCast,Rat.cast_ofNat] at hx
  exact ⟨(by positivity : 0≤(q.1:ℝ)/36).trans hx.1,hx.2.trans (by linarith)⟩

theorem convex_error {a b y eps x : ℝ} (ha : |a-y|≤eps) (hb : |b-y|≤eps)
    (h0 : 0≤x) (h1 : x≤1) :
    |(1-x)*a+x*b-y| ≤ eps := by
  obtain ⟨ha1,ha2⟩ := abs_le.mp ha
  obtain ⟨hb1,hb2⟩ := abs_le.mp hb
  have h := sub_nonneg.mpr h1
  apply abs_le.mpr
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left ha1 h,mul_le_mul_of_nonneg_left hb1 h0]
  · nlinarith [mul_le_mul_of_nonneg_left ha2 h,mul_le_mul_of_nonneg_left hb2 h0]

theorem oriented_error {L R : ℝ×ℝ} {a b e f x : ℝ} (s : Bool)
    (hl0 : |L.1-a|≤e) (hl1 : |L.2-a|≤e)
    (hr0 : |R.1-b|≤f) (hr1 : |R.2-b|≤f) (hx0 : 0≤x) (hx1 : x≤1) :
    |orientedTotal L R s x-(a+b)| ≤ e+f := by
  have upper (l r : ℝ) (hl : |l-a|≤e) (hr : |r-b|≤f) : |l+r-(a+b)|≤e+f := by
    rw [show l+r-(a+b)= (l-a)+(r-b) by ring]
    exact (abs_add_le _ _).trans (add_le_add hl hr)
  cases s
  · have H := convex_error (upper _ _ hl0 hr0) (upper _ _ hl1 hr1) hx0 hx1
    convert H using 2
    unfold orientedTotal
    simp
    ring
  · have H := convex_error (upper _ _ hl0 hr1) (upper _ _ hl1 hr0) hx0 hx1
    convert H using 2
    unfold orientedTotal
    simp
    ring

theorem GrowingWord.ternary (g : GrowingWord) (k : Nat) : (g.stream k).val ≤ 3 := by
  unfold GrowingWord.stream
  exact (g.good _ _ (List.getElem_mem (Classical.choose_spec (g.long_stage k)))).2

/-- The finite closure theorem gives a real sum of two actual infinite
ternary continued fractions, with the designated root prefixes.
This theorem alone DOES NOT assert any Markov or Lagrange membership:
all-position bounds and insertion/splice arguments are still separate. -/
theorem sum_realized_from_entry {rows : Array (List (Nat × Nat))} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true) (n : Node) (w0 : PairWords)
    (hn : Admissible rows n) (hInv : PairInv rows n w0)
    (hLegal : legal 0 w0.left (canonicalRow rows n.id).i = true ∧
      legal 0 w0.right (canonicalRow rows n.id).j = true)
    {y : ℝ} (hy : physicalHeight rows n w0 = y) :
    ∃ u v : Nat → PartialQuotient,
      (∀ k, (u k).val ≤ 3) ∧ (∀ k, (v k).val ≤ 3) ∧
      (∀ k b, b ∈ bans → ((List.range b.length).map (fun j => (u (k+j)).val)) ≠ b) ∧
      (∀ k b, b ∈ bans → ((List.range b.length).map (fun j => (v (k+j)).val)) ≠ b) ∧
      ((List.range w0.left.length).map (fun k => (u k).val)) = w0.left ∧
      ((List.range w0.right.length).map (fun k => (v k).val)) = w0.right ∧
      3+value 0 u+value 0 v = y := by
  obtain ⟨seq,hseq,hs,hrel⟩ := infinite_rows hc hn
  have hInv' : PairInv rows (seq 0) w0 := by rwa [hseq]
  obtain ⟨w,h0,hw,hpair,hl,hr⟩ := physical_growth hs hrel hInv'
  have hheight (k : Nat) : physicalHeight rows (seq k) (w k) = y := by
    induction k with
    | zero => rwa [hseq,h0]
    | succ k ih => rw [← physical_step_height (hs k) (hw k) (hpair k),ih]
  have hp := aligned_prefix (fun n => pairRel_prefix (hpair n))
  have hg := aligned_digits (fun n => ⟨(hw n).1,(hw n).2.1⟩)
  obtain ⟨hal,har⟩ := aligned_lengths hl hr
  let gl : GrowingWord := ⟨fun n => (alignPair w n).left,fun n => (hg n).1,fun n => (hp n).1,hal⟩
  let gr : GrowingWord := ⟨fun n => (alignPair w n).right,fun n => (hg n).2,fun n => (hp n).2,har⟩
  let a := value 0 gl.stream
  let b := value 0 gr.stream
  have gp1 : gl.words 0 = w0.left := by simp [gl,alignPair,h0]
  have gp2 : gr.words 0 = w0.right := by simp [gr,alignPair,h0]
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
  have hlegal := accumulated_legal_from (by rwa [hseq,h0]) hpair
  have avoid (n : Nat) (b : List Nat) (hb : b ∈ bans) :
      ¬b <:+: gl.words n ∧ ¬b <:+: gr.words n := by
    have hL := legal_no_ban_subword (by decide : 0<15) (hlegal n).1 hb
    have hR := legal_no_ban_subword (by decide : 0<15) (hlegal n).2 hb
    rcases aligned_perm w n with h|h
    · simpa only [gl,gr,h] using And.intro hL hR
    · simpa only [gl,gr,h,swapPair] using And.intro hR hL
  exact ⟨gl.stream,gr.stream,gl.ternary,gr.ternary,
    gl.no_banned_stream (fun n b hb => (avoid n b hb).1),
    gr.no_banned_stream (fun n b hb => (avoid n b hb).2),
    pref gl _ gp1,pref gr _ gp2,hyEq.symm⟩

theorem bud_sum_realized {rows : Array (List (Nat × Nat))} {certs : Array (CoverTree TraceDonor)}
    (hc : checkAll rows certs = true) (hroot : rootRowCheck rows = true)
    {y : ℝ} (h1 : 4377195833022159576/1000000000000000000 ≤ y)
    (h2 : y ≤ 437739/100000) :
    ∃ u v : Nat → PartialQuotient,
      (∀ k, (u k).val ≤ 3) ∧ (∀ k, (v k).val ≤ 3) ∧
      (∀ k b, b ∈ bans → ((List.range b.length).map (fun j => (u (k+j)).val)) ≠ b) ∧
      (∀ k b, b ∈ bans → ((List.range b.length).map (fun j => (v (k+j)).val)) ≠ b) ∧
      ((List.range leftRoot.length).map (fun k => (u k).val)) = leftRoot ∧
      ((List.range rightRoot.length).map (fun k => (v k).val)) = rightRoot ∧
      3+value 0 u+value 0 v = y := by
  obtain ⟨x,hx,seq,hseq,hs,hrel⟩ := bud_root_infinite_rows hc hroot h1 h2
  let n : Node := ⟨1593,18/41,30/43,rootRatio,x⟩
  have hn : Admissible rows n := by simpa only [hseq,n] using hs 0
  have hL : legal 0 leftRoot (canonicalRow rows n.id).i = true := by
    rw [show (canonicalRow rows n.id).i = 3 by norm_num [canonicalRow,n]]
    decide +kernel
  have hR : legal 0 rightRoot (canonicalRow rows n.id).j = true := by
    rw [show (canonicalRow rows n.id).j = 4 by norm_num [canonicalRow,n]]
    decide +kernel
  exact sum_realized_from_entry hc n ⟨leftRoot,rightRoot⟩ hn (root_pair_inv rows x)
    ⟨hL,hR⟩ (by change physicalHeight rows _ _ = y; rw [root_physical_height,hx])

#print axioms sum_realized_from_entry
#print axioms oriented_error
#print axioms bud_sum_realized
end Berstein.AdaptiveBudTraceCheck
