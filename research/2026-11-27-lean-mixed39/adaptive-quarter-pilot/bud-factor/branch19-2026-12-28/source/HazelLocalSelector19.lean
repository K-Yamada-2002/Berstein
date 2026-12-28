import HazelFullWitness19
import HazelBankJoint19

/-! Compose normal selected hybrid covers and the accepted recursive
protection bank into a total local selector. The coverage obligations
are explicit in this theorem: no claim that the current finite
certificate replays already establish them for all cells. -/
namespace Berstein.HazelLocalSelector19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelProtectRecursive19 Berstein.HazelHybridSafe19
open Berstein.HazelLandingSafety19 Berstein.HazelBankJoint19
open Berstein.HazelAdoptedAtom19 Berstein.HazelFullWitness19
open Berstein.HazelLocalSchedule19 Berstein.HazelChosenPath19
set_option maxRecDepth 50000
set_option maxHeartbeats 12000000

noncomputable def childNode (rows : Rows) (n : Node) (d : TraceDonor) (q : ℝ) (k : Int) : Node :=
  let row := canonicalRow rows n.id
  let l := actualAxis row.i d.left d.i n.a
  let t := actualAxis row.j d.right d.j n.b
  let ratio := n.ratio*(t.2-t.1)/(l.2-l.1)
  ⟨childId row d k,nextShapeL d n.a n.b k,nextShapeR d n.a n.b k,
    if k<0 then ratio else 1/ratio,if actualFlip row d k then 1-q else q⟩

theorem good_child {rows : Rows} (hv : validRows rows=true)
    {n : Node} {d : TraceDonor} {q : ℝ} {k : Int}
    (H : GoodAt (canonicalRow rows n.id) d q k n.a n.b n.ratio n.x) :
    Admissible rows (childNode rows n d q k) ∧ ChosenRel rows n (childNode rows n d q k) d q k := by
  let row := canonicalRow rows n.id
  unfold GoodAt at H
  obtain ⟨hi,hj,hk1,hk2,hL,hR,hg,hS1,hS2,hlo,hhi,hrow,hql,hqh,he⟩ := H
  let m := childNode rows n d q k
  have hb := child_canonical_box (row := row) hi hj ⟨hk1,hk2⟩ hS1 hS2 hlo hhi
  obtain ⟨p,hp,hpl,hph⟩ := table_check_semantic (row := row)
    (validRows_sound (row := row) hv) hrow hql hqh
  have hmem : Covers (canonicalNeed rows m.id) m.x := by
    refine ⟨((p.1:Rat)/208,(p.2:Rat)/208),?_,?_⟩
    · apply List.mem_map.mpr
      exact ⟨p,hp,rfl⟩
    · unfold Contains
      simp only [Rat.cast_div,Rat.cast_natCast,Rat.cast_ofNat]
      exact ⟨hpl,hph⟩
  exact ⟨⟨hb.1,hb.2,hmem⟩,⟨hi,hj,hk1,hk2,hL,hR,hg,rfl,rfl,rfl,rfl,rfl,he⟩⟩

theorem good_adopted {rows : Rows} (hv : validRows rows=true)
    {n : Node} {d : TraceDonor} {q : ℝ} {k : Int}
    (H : GoodAt (canonicalRow rows n.id) d q k n.a n.b n.ratio n.x)
    (hlt : d.band.1<d.band.2) (hcap : d.band.2≤208) :
    ∃ z, bandLo (canonicalRow rows n.id) d k≤z ∧ z<bandHi (canonicalRow rows n.id) d k ∧
      z<208 ∧ atomIn (rows[(childNode rows n d q k).id]?.getD []) z=true ∧
      (z:ℝ)/208≤(childNode rows n d q k).x ∧ (childNode rows n d q k).x≤((z:ℝ)+1)/208 := by
  let row := canonicalRow rows n.id
  have ⟨_,_,_,_,_,_,_,_,_,_,_,hrow,hql,hqh,_⟩ := H
  obtain ⟨z,hlo,hhi,hql',hqh'⟩ := adopted_coordinate (row:=row) (k:=k) hlt hcap hql hqh
  have hc : z<208 := by
    cases hf : actualFlip row d k <;> simp [bandHi,hf] at hhi <;> omega
  have ha := table_atom (row:=row) (validRows_sound hv) hrow hcap ⟨hlo,hhi⟩
  exact ⟨z,hlo,hhi,hc,ha,hql',hqh'⟩

def effective (grid : RankGrid) (id z : Nat) : Nat :=
  if grid id z=0 then 19 else grid id z

/-- The exact parsed first-rank grid, with unmonitored cells assigned an
effective fresh budget 19 for normal moves. The two parts are checked
against the same first-band arrays and base atoms, not an independent
rounded real coordinate. -/
structure GridSpec (rows : Rows) (p : RankPack) (grid : RankGrid) : Prop where
  base : ∀ id z, id<rowCount → z<208 → atomIn (rows[id]?.getD []) z=true →
    0<effective grid id z ∧ effective grid id z≤19 ∧
    (monitoredRow (canonicalRow rows id)=true →
      atomIn ((packFirst p (effective grid id z))[id]?.getD []) z=true)
  first : ∀ id z r, id<rowCount → z<208 → 0<r → r≤19 →
    atomIn ((packFirst p r)[id]?.getD []) z=true → grid id z=r

def Ready (accepted : JobKey → Bool) (s : Cell) : Prop :=
  s.duties=[] ∨ accepted (jobKey s.node.id s.atom s.rank s.duties)=true

def BankReady (bank : Bank) (grid : RankGrid) (accepted : JobKey → Bool) : Prop :=
  ∀ id z ps, (z,ps)∈(bank[id]?.getD []) →
    (∀ d∈ps, d.word≠[]) ∧ accepted (jobKey id z (effective grid id z) ps)=true

def JobNonempty (accepted : JobKey → Bool) : Prop :=
  ∀ id z r ps, accepted (jobKey id z r ps)=true → ∀ d∈ps, d.word≠[]

def NormalCoverage (rows : Rows) (p : RankPack) (flags : Flags) (bank : Bank) : Prop :=
  ∀ (s : Cell), s.Valid rows p → prune (s.row rows) s.rank s.duties=[] →
    FullHybridGood flags bank (s.row rows) (packMasks p) s.rank
      s.node.a s.node.b s.node.ratio s.node.x

def RecursiveCoverage (rows : Rows) (p : RankPack) (flags : Flags)
    (grid : RankGrid) (accepted : JobKey → Bool) : Prop :=
  ∀ (s : Cell), s.Valid rows p → Ready accepted s → prune (s.row rows) s.rank s.duties≠[] →
    FullRecursiveGood grid accepted flags (s.row rows) s.rank
      (prune (s.row rows) s.rank s.duties) s.node.a s.node.b s.node.ratio s.node.x

theorem normal_successor {rows : Rows} {p : RankPack} {flags : Flags}
    {bank : Bank} {grid : RankGrid} {accepted : JobKey → Bool}
    (hv : validRows rows=true) (hs : sizesCheck p=true) (hp : stepCheck p rows=true)
    (hg : GridSpec rows p grid) (hu : UniqueBank bank) (hb : BankReady bank grid accepted)
    {s : Cell} (hs' : s.Valid rows p) (hpr : prune (s.row rows) s.rank s.duties=[])
    (hgood : FullHybridGood flags bank (s.row rows) (packMasks p) s.rank
      s.node.a s.node.b s.node.ratio s.node.x) :
    Nonempty (Selection rows p flags (Ready accepted) s) := by
  obtain ⟨d,q,k,hgood,hkl,hkh,hbl,hbh,hhands,hr,ht,hf⟩ := hgood
  let row := s.row rows
  let m := childNode rows s.node d q k
  obtain ⟨hm,hrel⟩ := good_child hv hgood
  obtain ⟨z,hlo,hhi,hz,hbase,hxl,hxh⟩ := good_adopted hv hgood hbl hbh
  change bandLo row d k≤z at hlo
  change z<bandHi row d k at hhi
  let r := effective grid m.id z
  have H := hg.base m.id z hm.1 hz hbase
  have hfollow := of_decide_eq_true (Bool.and_eq_true_iff.mp hr).1
  have hcost : 0<cost row d → r≤s.rank-cost row d := by
    intro hc
    obtain ⟨l,hl,hlr,ha⟩ := lower_first_rank_of_atom hs hp hr hc hs'.2.2.1 hkl hkh hm.1 hbh ⟨hlo,hhi⟩
    have hl19 : l≤19 := hlr.trans ((Nat.sub_le _ _).trans hs'.2.2.1)
    have eg := hg.first m.id z l hm.1 hz hl hl19 ha
    dsimp [r,effective]
    simp only [eg,show l≠0 by omega,if_false]
    exact hlr
  have hmake (ps : List Duty) (hps : ∀ e∈ps, e.word≠[])
      (hready : Ready accepted ⟨m,r,z,ps⟩)
      (hsub : ∀ e∈landingDuties flags row d k z, e∈ps) :
      Nonempty (Selection rows p flags (Ready accepted) s) := by
    refine ⟨⟨⟨m,r,z,ps⟩,⟨⟨hm,H.1,H.2.1,hz,hbase,hxl,hxh,H.2.2,hps⟩,hready⟩,
      d,q,k,hrel,⟨hlo,hhi⟩,hhands,ht,hfollow,hcost,?_,hsub⟩⟩
    exact ⟨[],by rw [hpr]; rfl,by simp⟩
  rcases joint_bank_landing hu hf hkl hkh ⟨hlo,hhi⟩ with hempty|⟨ps,hmem,hsub⟩
  · change landingDuties flags row d k z=[] at hempty
    exact hmake [] (by simp) (Or.inl rfl) (by simp [hempty])
  · obtain ⟨hps,ha⟩ := hb _ _ _ hmem
    exact hmake ps hps (Or.inr ha) hsub

theorem no_flag_row_empty {flags : Flags} {row : RowData} {d : TraceDonor}
    {k : Int} {z : Nat} (h : rowNoFlags flags row d k=true)
    (hz : bandLo row d k≤z ∧ z<bandHi row d k) :
    landingDuties flags row d k z=[] := by
  apply List.eq_nil_iff_forall_not_mem.mpr
  intro x hx
  unfold landingDuties firedFlags at hx
  obtain ⟨f,hf,_⟩ := List.mem_map.mp hx
  obtain ⟨hm,hfire⟩ := List.mem_filter.mp hf
  have H := Bool.and_eq_true_iff.mp hfire
  have he : f.z=z := of_decide_eq_true H.1
  have hN := List.all_eq_true.mp h f hm
  simp [he,hz,H.2] at hN

theorem protected_successor {rows : Rows} {p : RankPack} {flags : Flags}
    {grid : RankGrid} {accepted : JobKey → Bool}
    (hv : validRows rows=true) (hg : GridSpec rows p grid) (hne : JobNonempty accepted)
    {s : Cell}
    (hgood : FullRecursiveGood grid accepted flags (s.row rows) s.rank
      (prune (s.row rows) s.rank s.duties) s.node.a s.node.b s.node.ratio s.node.x) :
    Nonempty (Selection rows p flags (Ready accepted) s) := by
  obtain ⟨d,q,k,hgood,hkl,hkh,hbl,hbh,hhands,hfollow,hc,ht⟩ := hgood
  let row := s.row rows
  let m := childNode rows s.node d q k
  obtain ⟨hm,hrel⟩ := good_child hv hgood
  obtain ⟨z,hlo,hhi,hz,hbase,hxl,hxh⟩ := good_adopted hv hgood hbl hbh
  change bandLo row d k≤z at hlo
  change z<bandHi row d k at hhi
  have hmem : z∈List.range' (bandLo row d k) (bandHi row d k-bandLo row d k) := by
    apply List.mem_range'.2
    refine ⟨z-bandLo row d k,by omega,?_⟩
    simp; omega
  obtain ⟨next,ha,hnf,hrpos,hrle,hjob⟩ := checkChild_sound hc hmem
  change 0<grid m.id z at hrpos
  change grid m.id z≤landingRank s.rank row d at hrle
  let r := effective grid m.id z
  have he : r=grid m.id z := by
    dsimp [r,effective]; simp [show grid m.id z≠0 by exact Nat.ne_of_gt hrpos]
  have H := hg.base m.id z hm.1 hz hbase
  have hcost : 0<cost row d → r≤s.rank-cost row d := by
    intro h
    rw [he]
    simpa [landingRank,show cost row d≠0 by omega] using hrle
  have hready : Ready accepted ⟨m,r,z,next⟩ := by
    rcases hjob with h|h
    · exact Or.inl h
    · right
      change accepted (jobKey m.id z r next)=true
      rw [he]
      exact h.2
  have hps : ∀ x∈next, x.word≠[] := by
    rcases hjob with h|h
    · simp [h]
    · exact hne _ _ _ _ h.2
  have hempty := no_flag_row_empty hnf ⟨hlo,hhi⟩
  exact ⟨⟨⟨m,r,z,next⟩,⟨⟨hm,H.1,H.2.1,hz,hbase,hxl,hxh,H.2.2,hps⟩,hready⟩,
    d,q,k,hrel,⟨hlo,hhi⟩,hhands,ht,hfollow,hcost,⟨next,ha,fun _ hx => hx⟩,by simp [hempty]⟩⟩

theorem selector_of_coverage {rows : Rows} {p : RankPack} {flags : Flags}
    {bank : Bank} {grid : RankGrid} {accepted : JobKey → Bool}
    (hv : validRows rows=true) (hs : sizesCheck p=true) (hp : stepCheck p rows=true)
    (hg : GridSpec rows p grid) (hu : UniqueBank bank) (hb : BankReady bank grid accepted)
    (hne : JobNonempty accepted)
    (hn : NormalCoverage rows p flags bank)
    (hr : RecursiveCoverage rows p flags grid accepted) :
    Selector rows p flags (Ready accepted) := by
  intro s h
  by_cases he : prune (s.row rows) s.rank s.duties=[]
  · exact normal_successor hv hs hp hg hu hb h.1 he (hn s h.1 he)
  · exact protected_successor hv hg hne (hr s h.1 h.2 he)

#print axioms good_child
#print axioms good_adopted
#print axioms normal_successor
#print axioms protected_successor
#print axioms selector_of_coverage
end Berstein.HazelLocalSelector19
