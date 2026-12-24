import HazelRankSound
import HazelCanonicalLanding

/-! A ranked infinite normalized path from the ordinary closed table and
complete ranked masks. This is the next proof bridge, conditional on
full ranked replay and the mask-at-maximum property. The separate
physical period-length and noncentral guard proofs remain outstanding. -/
namespace Berstein.HazelRankPilot
open Berstein.AdaptiveHazelPacket Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelPeriodPilot

def monitoredRow (row : RowData) : Bool := monitored row.i || monitored row.j

structure RankedNode where
  node : Node
  level : Nat

def RankedAdmissible (rows : Array (List (Nat × Nat))) (masks : RankMasks)
    (maxLevel : Nat) (n : RankedNode) : Prop :=
  Admissible rows n.node ∧ 0 < n.level ∧ n.level ≤ maxLevel ∧
    (monitoredRow (canonicalRow rows n.node.id) = true →
      Covers (canonicalNeed (masks n.level) n.node.id) n.node.x)

/-- Retain the actual selected donor in the ranked relation. -/
def RankedRel (rows : Array (List (Nat × Nat))) (n m : RankedNode) : Prop :=
  let row := canonicalRow rows n.node.id
  ∃ (d : TraceDonor) (q : ℝ) (k : Int),
    let l := actualAxis row.i d.left d.i n.node.a
    let t := actualAxis row.j d.right d.j n.node.b
    GoodAt row d q k n.node.a n.node.b n.node.ratio n.node.x ∧
    m.node.id = childId row d k ∧
    m.node.a = nextShapeL d n.node.a n.node.b k ∧
    m.node.b = nextShapeR d n.node.a n.node.b k ∧
    m.node.ratio = (if k<0 then n.node.ratio*(t.2-t.1)/(l.2-l.1)
      else 1/(n.node.ratio*(t.2-t.1)/(l.2-l.1))) ∧
    m.node.x = (if actualFlip row d k then 1-q else q) ∧
    (keepsCycle row d = true → m.level = n.level-cost d ∧ m.level < n.level)

theorem rankedRel_to_rel {rows : Array (List (Nat × Nat))} {n m : RankedNode}
    (h : RankedRel rows n m) : Rel rows n.node m.node := by
  unfold RankedRel at h
  obtain ⟨d,q,k,hg,hmID,hmA,hmB,hmR,hmX,_⟩ := h
  unfold GoodAt at hg
  obtain ⟨hi,hj,hk1,hk2,hL,hR,hp,_,_,_,_,_,_,_,he⟩ := hg
  exact ⟨d,q,k,hi,hj,hk1,hk2,hL,hR,hp,hmID,hmA,hmB,hmR,hmX,he⟩

def RankedCovers (rows : Array (List (Nat × Nat))) (masks : RankMasks)
    (maxLevel : Nat) : Prop :=
  ∀ id < 1478232, monitoredRow (canonicalRow rows id) = true →
    ∀ l, 0 < l → l ≤ maxLevel →
      ∃ tree : CoverTree TraceDonor,
        let row := canonicalRow rows id
        check (checkRankDonor row masks l) (canonicalBox row id)
          (canonicalNeed (masks l) id) tree = true

def FullRankMask (rows : Array (List (Nat × Nat))) (masks : RankMasks)
    (maxLevel : Nat) : Prop :=
  ∀ id < 1478232, monitoredRow (canonicalRow rows id) = true →
    ∀ x : ℝ, Covers (canonicalNeed rows id) x →
      Covers (canonicalNeed (masks maxLevel) id) x

def RankLocalSound (rows : Array (List (Nat × Nat))) (masks : RankMasks)
    (maxLevel : Nat) : Prop :=
  ∀ id < 1478232, monitoredRow (canonicalRow rows id) = true →
    ∀ l, 0 < l → l ≤ maxLevel →
      ∀ a b r x : ℝ,
        InBox (canonicalBox (canonicalRow rows id) id) a b r →
        Covers (canonicalNeed (masks l) id) x →
        RankGood (canonicalRow rows id) masks l a b r x

theorem rankedCovers_local {rows : Array (List (Nat × Nat))} {masks : RankMasks}
    {maxLevel : Nat} (hv : ∀ l, validRows (masks l) = true)
    (h : RankedCovers rows masks maxLevel) : RankLocalSound rows masks maxLevel := by
  intro id hi hm l hl hmax a b r x hbox hx
  obtain ⟨tree,ht⟩ := h id hi hm l hl hmax
  exact rank_tree_sound hv ht hbox hx hbox.1 hbox.2.1

theorem row_not_monitored_no_keep {row : RowData} {d : TraceDonor}
    (h : monitoredRow row = false) : keepsCycle row d = false := by
  unfold monitoredRow at h
  have H := Bool.or_eq_false_iff.mp h
  simp [keepsCycle,H.1,H.2]

theorem ranked_next_local {rows : Array (List (Nat × Nat))}
    {certs : Array (CoverTree TraceDonor)} {masks : RankMasks} {maxLevel : Nat}
    (hc : checkAll rows certs = true) (hv : ∀ l, validRows (masks l) = true)
    (hrank : RankLocalSound rows masks maxLevel) (hfull : FullRankMask rows masks maxLevel)
    (hmax : 0 < maxLevel) {n : RankedNode} (hn : RankedAdmissible rows masks maxLevel n) :
    ∃ m : RankedNode, RankedAdmissible rows masks maxLevel m ∧ RankedRel rows n m := by
  let row := canonicalRow rows n.node.id
  have hnode := hn.1
  have hgood : RankGood row masks n.level n.node.a n.node.b n.node.ratio n.node.x := by
    by_cases hmon : monitoredRow row = true
    · exact hrank n.node.id hnode.1 hmon n.level hn.2.1 hn.2.2.1
        n.node.a n.node.b n.node.ratio n.node.x hnode.2.1 (hn.2.2.2 hmon)
    · have H := checkAll_sound hc hnode.1 hnode.2.1 hnode.2.2
      change ∃ d q k, GoodAt row d q k n.node.a n.node.b n.node.ratio n.node.x at H
      obtain ⟨d,q,k,H⟩ := H
      refine ⟨d,q,k,H,?_⟩
      intro hkeep
      have hfalse : monitoredRow row = false := Bool.eq_false_iff.mpr hmon
      rw [row_not_monitored_no_keep hfalse] at hkeep
      contradiction
  obtain ⟨d,q,k,hg,hLower⟩ := hgood
  have hg' := hg
  unfold GoodAt at hg'
  obtain ⟨hi,hj,hk1,hk2,hL,hR,hp,hS1,hS2,hlo,hhi,hrow,hql,hqh,he⟩ := hg'
  let l := actualAxis row.i d.left d.i n.node.a
  let t := actualAxis row.j d.right d.j n.node.b
  let ratio := n.node.ratio*(t.2-t.1)/(l.2-l.1)
  let mnode : Node := ⟨childId row d k,nextShapeL d n.node.a n.node.b k,
    nextShapeR d n.node.a n.node.b k,if k<0 then ratio else 1/ratio,
    if actualFlip row d k then 1-q else q⟩
  let m : RankedNode := ⟨mnode,if keepsCycle row d then n.level-cost d else maxLevel⟩
  have hb := child_canonical_box (row := row) hi hj ⟨hk1,hk2⟩ hS1 hS2 hlo hhi
  have valid : validRows rows = true := by
    unfold checkAll at hc
    simp only [Bool.and_eq_true,decide_eq_true_eq] at hc
    exact hc.1.2
  obtain ⟨p,hp',hpl,hph⟩ := table_check_semantic (row := row)
    (validRows_sound valid) hrow hql hqh
  have hmem : Covers (canonicalNeed rows mnode.id) mnode.x := by
    refine ⟨((p.1:Rat)/208,(p.2:Rat)/208),?_,?_⟩
    · apply List.mem_map.mpr
      exact ⟨p,hp',rfl⟩
    · unfold Contains
      simp only [Rat.cast_div,Rat.cast_natCast,Rat.cast_ofNat]
      exact ⟨hpl,hph⟩
  have hmnode : Admissible rows mnode := ⟨hb.1,hb.2,hmem⟩
  have hlevels : 0 < m.level ∧ m.level ≤ maxLevel := by
    by_cases hkeep : keepsCycle row d = true
    · have H := hLower hkeep
      simp only [m,hkeep,if_true]
      exact ⟨H.1,H.2.1.le.trans hn.2.2.1⟩
    · simpa [m,hkeep] using hmax
  have hranked : RankedAdmissible rows masks maxLevel m := by
    refine ⟨hmnode,hlevels.1,hlevels.2,?_⟩
    intro hmon
    by_cases hkeep : keepsCycle row d = true
    · obtain ⟨_,_,p,hp,hpl,hph⟩ := hLower hkeep
      simp only [m,hkeep,if_true]
      refine ⟨((p.1:Rat)/208,(p.2:Rat)/208),?_,?_⟩
      · apply List.mem_map.mpr
        exact ⟨p,hp,rfl⟩
      · unfold Contains
        simp only [Rat.cast_div,Rat.cast_natCast,Rat.cast_ofNat]
        exact ⟨hpl,hph⟩
    · simp only [m,hkeep,Bool.false_eq_true,if_false]
      exact hfull mnode.id hb.1 hmon mnode.x hmem
  refine ⟨m,hranked,d,q,k,hg,rfl,rfl,rfl,rfl,rfl,?_⟩
  intro hkeep
  change keepsCycle row d = true at hkeep
  have H := hLower hkeep
  simp only [m,hkeep,if_true,true_and]
  exact H.2.1

/-- Under the complete ordinary and ranked cover checks there is an
infinite normalized path with the selected common rank decreasing on
every continuing periodic branch. -/
theorem infinite_ranked_rows_local {rows : Array (List (Nat × Nat))}
    {certs : Array (CoverTree TraceDonor)} {masks : RankMasks} {maxLevel : Nat}
    (hc : checkAll rows certs = true) (hv : ∀ l, validRows (masks l) = true)
    (hrank : RankLocalSound rows masks maxLevel) (hfull : FullRankMask rows masks maxLevel)
    (hmax : 0 < maxLevel) {n : RankedNode} (hn : RankedAdmissible rows masks maxLevel n) :
    ∃ seq : Nat → RankedNode, seq 0 = n ∧
      (∀ k, RankedAdmissible rows masks maxLevel (seq k)) ∧
      (∀ k, RankedRel rows (seq k) (seq (k+1))) := by
  classical
  let next (p : {n : RankedNode // RankedAdmissible rows masks maxLevel n}) :
      {n : RankedNode // RankedAdmissible rows masks maxLevel n} :=
    ⟨Classical.choose (ranked_next_local hc hv hrank hfull hmax p.property),
      (Classical.choose_spec (ranked_next_local hc hv hrank hfull hmax p.property)).1⟩
  let f : Nat → {n : RankedNode // RankedAdmissible rows masks maxLevel n} :=
    Nat.rec ⟨n,hn⟩ (fun _ p => next p)
  exact ⟨fun k => (f k).val,rfl,fun k => (f k).property,
    fun k => (Classical.choose_spec (ranked_next_local hc hv hrank hfull hmax (f k).property)).2⟩

theorem infinite_ranked_rows {rows : Array (List (Nat × Nat))}
    {certs : Array (CoverTree TraceDonor)} {masks : RankMasks} {maxLevel : Nat}
    (hc : checkAll rows certs = true) (hv : ∀ l, validRows (masks l) = true)
    (hrank : RankedCovers rows masks maxLevel) (hfull : FullRankMask rows masks maxLevel)
    (hmax : 0 < maxLevel) {n : RankedNode} (hn : RankedAdmissible rows masks maxLevel n) :
    ∃ seq : Nat → RankedNode, seq 0 = n ∧
      (∀ k, RankedAdmissible rows masks maxLevel (seq k)) ∧
      (∀ k, RankedRel rows (seq k) (seq (k+1))) :=
  infinite_ranked_rows_local hc hv (rankedCovers_local hv hrank) hfull hmax hn

/-- The selected donor's actual number of appended digits on either
continuing physical arm is paid by the common rank drop. The landing
state stays in the certified periodic phases, including empty moves. -/
theorem rankedRel_cost_bounds {rows : Array (List (Nat × Nat))}
    {n m : RankedNode} (hn : Admissible rows n.node) (hm : 0 < m.level)
    (h : RankedRel rows n m) :
    let row := canonicalRow rows n.node.id
    ∃ (d : TraceDonor) (q : ℝ) (k : Int),
      GoodAt row d q k n.node.a n.node.b n.node.ratio n.node.x ∧
      (monitored row.i = true → extremeFlag row.i d.left d.i (low row.i) = true →
        monitored d.i = true ∧ d.left.length + m.level ≤ n.level ∧ m.level < n.level) ∧
      (monitored row.j = true → extremeFlag row.j d.right d.j (low row.j) = true →
        monitored d.j = true ∧ d.right.length + m.level ≤ n.level ∧ m.level < n.level) := by
  let row := canonicalRow rows n.node.id
  have hi : row.i < 42 := by
    have h := hn.1
    unfold row canonicalRow
    simp only
    omega
  have hj : row.j < 42 := by
    unfold row canonicalRow
    simp only
    omega
  unfold RankedRel at h
  obtain ⟨d,q,k,hg,_,_,_,_,_,hcost⟩ := h
  have hg' := hg
  unfold GoodAt at hg'
  obtain ⟨_,_,_,_,hL,hR,_,_,_,_,_,_,_,_,_⟩ := hg'
  refine ⟨d,q,k,hg,?_,?_⟩
  · intro hmon hflag
    change monitored row.i = true at hmon
    change extremeFlag row.i d.left d.i (low row.i) = true at hflag
    have hkeep : keepsCycle row d = true := by simp [keepsCycle,hmon,hflag]
    obtain ⟨hland,_⟩ := extremeFlag_monitored_landing hi hmon hL hflag
    obtain ⟨heq,hlt⟩ := hcost hkeep
    have hc := cost_left hland
    exact ⟨hland,by omega,hlt⟩
  · intro hmon hflag
    change monitored row.j = true at hmon
    change extremeFlag row.j d.right d.j (low row.j) = true at hflag
    have hkeep : keepsCycle row d = true := by simp [keepsCycle,hmon,hflag]
    obtain ⟨hland,_⟩ := extremeFlag_monitored_landing hj hmon hR hflag
    obtain ⟨heq,hlt⟩ := hcost hkeep
    have hc := cost_right hland
    exact ⟨hland,by omega,hlt⟩

#print axioms rankedRel_to_rel
#print axioms ranked_next_local
#print axioms infinite_ranked_rows
#print axioms rankedRel_cost_bounds
end Berstein.HazelRankPilot
