import HazelRankMono

/-! A rank-aware certificate must keep the numerical choice restrictions.
The original local rank prototype did not retain the rank-dependent
word-length cap in its semantic relation, and reset to the maximum
rank rather than the least available rank. The reach checks of the
December 23 strategy require both. This module adds those obligations
without changing the ordinary Hazel checker or its fixed replay. -/

namespace Berstein.HazelRankPilot
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelPeriodPilot

def donorLength (d : TraceDonor) := d.left.length + d.right.length

def rankLengthCap (level : Nat) := min 8 (level+3)

def cappedRankDonor (row : RowData) (masks : RankMasks) (level : Nat)
    (box : Box) (don : Donated TraceDonor) : Bool :=
  checkRankDonor row masks level box don &&
    decide (donorLength don.certificate ≤ rankLengthCap level)

def CappedRankGood (row : RowData) (masks : RankMasks) (level : Nat)
    (a b r x : ℝ) : Prop :=
  ∃ d q k, GoodAt row d q k a b r x ∧
    donorLength d ≤ rankLengthCap level ∧
    (keepsCycle row d = true → LowerLanding row masks level d q k)

theorem cappedRankDonor_sound {row : RowData} {masks : RankMasks} {level : Nat}
    {box : Box} {don : Donated TraceDonor} {a b r x : ℝ}
    (hv : ∀ l, validRows (masks l) = true)
    (hc : cappedRankDonor row masks level box don = true)
    (hbox : InBox box a b r) (hx : Contains don.band x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    CappedRankGood row masks level a b r x := by
  obtain ⟨hRank,hCap⟩ := Bool.and_eq_true_iff.mp hc
  obtain ⟨hOrd,hBand⟩ := Bool.and_eq_true_iff.mp hRank
  obtain ⟨q,k,hgood,hklo,hkhi⟩ := checkDonor_sound_witness hOrd hbox hx hS1 hS2
  refine ⟨don.certificate,q,k,hgood,of_decide_eq_true hCap,?_⟩
  intro hkeep
  let d := don.certificate
  let z := (k-d.first).toNat
  have hz : d.first+(z:Int)=k := by dsimp [z,d] at *; omega
  have hb : z < (d.last-d.first+1).toNat := by dsimp [z,d] at *; omega
  have hgood' := hgood
  unfold GoodAt at hgood'
  obtain ⟨_,_,_,_,_,_,_,_,_,_,_,_,hql,hqh,_⟩ := hgood'
  have H := lower_rank_band (k := z) hBand hkeep (hv _) hb hql hqh
  change LowerLanding row masks level d q k
  unfold LowerLanding
  rw [← hz]
  exact H

theorem capped_rank_tree_sound {row : RowData} {masks : RankMasks} {level : Nat}
    {box : Box} {need : List Band} {tree : CoverTree TraceDonor}
    {a b r x : ℝ}
    (hv : ∀ l, validRows (masks l) = true)
    (hc : check (cappedRankDonor row masks level) box need tree = true)
    (hbox : InBox box a b r) (hx : Covers need x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    CappedRankGood row masks level a b r x := by
  let G := fun a b r x => Encl sides[row.i]!.shape a → Encl sides[row.j]!.shape b →
    CappedRankGood row masks level a b r x
  have H := Berstein.AdaptiveBudCoverTree.check_sound (Good := G)
    (fun _ _ _ _ _ _ h hb hx hS1 hS2 => cappedRankDonor_sound hv h hb hx hS1 hS2)
    hbox hx hc
  exact H hS1 hS2

theorem cappedRankDonor_mono {row : RowData} {masks : RankMasks} {l u : Nat}
    {box : Box} {don : Donated TraceDonor} (hm : MasksMono masks) (hle : l ≤ u)
    (h : cappedRankDonor row masks l box don = true) :
    cappedRankDonor row masks u box don = true := by
  obtain ⟨h1,h2⟩ := Bool.and_eq_true_iff.mp h
  refine Bool.and_eq_true_iff.mpr ⟨checkRankDonor_mono hm hle h1,?_⟩
  have hc := of_decide_eq_true h2
  unfold rankLengthCap at hc
  exact decide_eq_true (hc.trans (min_le_min le_rfl (by omega)))

def CappedFirstRankCovers (rows : Array (List (Nat × Nat))) (masks : RankMasks)
    (maxLevel : Nat) : Prop :=
  ∀ id < 1478232, monitoredRow (canonicalRow rows id) = true →
    ∀ l, 0 < l → l ≤ maxLevel → ∀ x : ℝ,
      Covers (canonicalNeed (masks l) id) x →
      ∃ (r : Nat) (need : List Band) (tree : CoverTree TraceDonor),
        0 < r ∧ r ≤ l ∧ Covers need x ∧
        check (cappedRankDonor (canonicalRow rows id) masks r)
          (canonicalBox (canonicalRow rows id) id) need tree = true

def CappedRankLocalSound (rows : Array (List (Nat × Nat))) (masks : RankMasks)
    (maxLevel : Nat) : Prop :=
  ∀ id < 1478232, monitoredRow (canonicalRow rows id) = true →
    ∀ l, 0 < l → l ≤ maxLevel →
      ∀ a b r x : ℝ,
        InBox (canonicalBox (canonicalRow rows id) id) a b r →
        Covers (canonicalNeed (masks l) id) x →
        CappedRankGood (canonicalRow rows id) masks l a b r x

theorem capped_first_rank_local {rows : Array (List (Nat × Nat))} {masks : RankMasks}
    {maxLevel : Nat} (hm : MasksMono masks)
    (hv : ∀ l, validRows (masks l) = true)
    (h : CappedFirstRankCovers rows masks maxLevel) :
    CappedRankLocalSound rows masks maxLevel := by
  intro id hi hmon l hl hmax a b r x hbox hx
  obtain ⟨level,need,tree,_,hle,hneed,hcheck⟩ := h id hi hmon l hl hmax x hx
  exact capped_rank_tree_sound hv
    (cover_check_mono (fun _ _ H => cappedRankDonor_mono hm hle H) hcheck)
    hbox hneed hbox.1 hbox.2.1

/-- Keep the actual minimum available rank at a monitored landing.
An unmonitored row uses the maximum rank; it will use the ordinary
table, not the ranked table. -/
def LeastRank (rows : Array (List (Nat × Nat))) (masks : RankMasks)
    (maxLevel : Nat) (n : RankedNode) : Prop :=
  RankedAdmissible rows masks maxLevel n ∧
    (monitoredRow (canonicalRow rows n.node.id) = true →
      ∀ l, 0 < l → l < n.level →
        ¬ Covers (canonicalNeed (masks l) n.node.id) n.node.x) ∧
    (monitoredRow (canonicalRow rows n.node.id) = false → n.level = maxLevel)

theorem choose_least_rank {rows : Array (List (Nat × Nat))} {masks : RankMasks}
    {maxLevel : Nat} {node : Node} {u : Nat}
    (hn : Admissible rows node) (hu : 0 < u) (hum : u ≤ maxLevel)
    (hm : monitoredRow (canonicalRow rows node.id) = true)
    (hx : Covers (canonicalNeed (masks u) node.id) node.x) :
    ∃ n : RankedNode, n.node = node ∧ n.level ≤ u ∧ LeastRank rows masks maxLevel n := by
  classical
  let P (l : Nat) := 0 < l ∧ Covers (canonicalNeed (masks l) node.id) node.x
  have hP : ∃ l, P l := ⟨u,hu,hx⟩
  let j := Nat.find hP
  have hj := Nat.find_spec hP
  have hju : j ≤ u := Nat.find_min' hP ⟨hu,hx⟩
  refine ⟨⟨node,j⟩,rfl,hju,⟨⟨hn,hj.1,hju.trans hum,fun _ => hj.2⟩,?_,?_⟩⟩
  · intro _ l hl hlj hcov
    exact Nat.find_min hP hlj ⟨hl,hcov⟩
  · intro H
    simp [hm] at H

theorem choose_reset_rank {rows : Array (List (Nat × Nat))} {masks : RankMasks}
    {maxLevel : Nat} {node : Node}
    (hn : Admissible rows node) (hmax : 0 < maxLevel)
    (hfull : FullRankMask rows masks maxLevel) :
    ∃ n : RankedNode, n.node = node ∧ LeastRank rows masks maxLevel n := by
  by_cases hm : monitoredRow (canonicalRow rows node.id) = true
  · obtain ⟨n,he,_,hc⟩ := choose_least_rank hn hmax le_rfl hm
      (hfull node.id hn.1 hm node.x hn.2.2)
    exact ⟨n,he,hc⟩
  · have hf : monitoredRow (canonicalRow rows node.id) = false := Bool.eq_false_iff.mpr hm
    refine ⟨⟨node,maxLevel⟩,rfl,⟨⟨hn,hmax,le_rfl,?_⟩,?_,fun _ => rfl⟩⟩
    · intro H
      exact False.elim (hm H)
    · intro H
      exact False.elim (hm H)

/-- Retain the word limit lost by the original GoodAt conclusion. -/
theorem ordinary_tree_length_sound {row : RowData}
    {box : Box} {need : List Band} {tree : CoverTree TraceDonor}
    {a b r x : ℝ}
    (hc : check (checkDonor row) box need tree = true)
    (hbox : InBox box a b r) (hx : Covers need x)
    (hS1 : Encl sides[row.i]!.shape a) (hS2 : Encl sides[row.j]!.shape b) :
    ∃ d q k, GoodAt row d q k a b r x ∧ donorLength d ≤ 8 := by
  let G := fun a b r x => Encl sides[row.i]!.shape a → Encl sides[row.j]!.shape b →
    ∃ d q k, GoodAt row d q k a b r x ∧ donorLength d ≤ 8
  have H := Berstein.AdaptiveBudCoverTree.check_sound (Good := G)
    (fun _ don _ _ _ _ h hb hx hS1 hS2 => by
      obtain ⟨q,k,hg,_,_⟩ := checkDonor_sound_witness h hb hx hS1 hS2
      refine ⟨don.certificate,q,k,hg,?_⟩
      unfold checkDonor at h
      simp only [Bool.and_eq_true,decide_eq_true_eq] at h
      unfold donorLength
      aesop) hbox hx hc
  exact H hS1 hS2

/-- Same explicit donor, bin and affine coordinate as the ordinary
geometric successor, but the rank can be lowered further to its least
available value. -/
def BoundedRelAt (rows : Array (List (Nat × Nat))) (n m : RankedNode)
    (d : TraceDonor) (q : ℝ) (k : Int) : Prop :=
  let row := canonicalRow rows n.node.id
  let l := actualAxis row.i d.left d.i n.node.a
  let t := actualAxis row.j d.right d.j n.node.b
  GoodAt row d q k n.node.a n.node.b n.node.ratio n.node.x ∧
    donorLength d ≤ rankLengthCap n.level ∧
    m.node.id = childId row d k ∧
    m.node.a = nextShapeL d n.node.a n.node.b k ∧
    m.node.b = nextShapeR d n.node.a n.node.b k ∧
    m.node.ratio = (if k<0 then n.node.ratio*(t.2-t.1)/(l.2-l.1)
      else 1/(n.node.ratio*(t.2-t.1)/(l.2-l.1))) ∧
    m.node.x = (if actualFlip row d k then 1-q else q) ∧
    (keepsCycle row d = true → m.level + cost d ≤ n.level ∧ m.level < n.level)

def BoundedRel (rows : Array (List (Nat × Nat))) (n m : RankedNode) : Prop :=
  ∃ d q k, BoundedRelAt rows n m d q k

theorem boundedRel_to_rel {rows : Array (List (Nat × Nat))} {n m : RankedNode}
    (h : BoundedRel rows n m) : Rel rows n.node m.node := by
  obtain ⟨d,q,k,hg,_,hmID,hmA,hmB,hmR,hmX,_⟩ := h
  unfold GoodAt at hg
  obtain ⟨hi,hj,hk1,hk2,hL,hR,hp,_,_,_,_,_,_,_,he⟩ := hg
  exact ⟨d,q,k,hi,hj,hk1,hk2,hL,hR,hp,hmID,hmA,hmB,hmR,hmX,he⟩

theorem kept_landing_monitored {rows : Array (List (Nat × Nat))} {n : RankedNode}
    {d : TraceDonor} {q : ℝ} {k : Int}
    (hid : n.node.id < 1478232)
    (hg : GoodAt (canonicalRow rows n.node.id) d q k n.node.a n.node.b n.node.ratio n.node.x)
    (hk : keepsCycle (canonicalRow rows n.node.id) d = true) :
    monitoredRow (canonicalRow rows (childId (canonicalRow rows n.node.id) d k)) = true := by
  let row := canonicalRow rows n.node.id
  have hri : row.i < 42 := by unfold row canonicalRow; simp only; omega
  have hrj : row.j < 42 := by unfold row canonicalRow; simp only; omega
  unfold GoodAt at hg
  obtain ⟨hi,hj,hk1,hk2,hL,hR,_,_,_,_,_,_,_,_,_⟩ := hg
  have H := rowId_structure hi hj (actualParity_lt row d) ⟨hk1,hk2⟩
  dsimp only at H
  have hI : (canonicalRow rows (childId row d k)).i = if k<0 then d.i else d.j := H.2.1
  have hJ : (canonicalRow rows (childId row d k)).j = if k<0 then d.j else d.i := H.2.2.1
  change keepsCycle row d = true at hk
  simp only [keepsCycle,Bool.or_eq_true,Bool.and_eq_true] at hk
  unfold monitoredRow
  change monitored (canonicalRow rows (childId row d k)).i ||
    monitored (canonicalRow rows (childId row d k)).j
  rw [hI,hJ]
  rcases hk with H|H
  · have he := (extremeFlag_monitored_landing hri H.1 hL H.2).1
    by_cases h : k<0 <;> simp [h,he]
  · have he := (extremeFlag_monitored_landing hrj H.1 hR H.2).1
    by_cases h : k<0 <;> simp [h,he]

/-- The same selected donor meets the length cap and the actual least
rank at the landing. This is the rank-selection interface the reach
bounds need, not a proof of those numerical reach bounds themselves. -/
theorem least_rank_next {rows : Array (List (Nat × Nat))}
    {certs : Array (CoverTree TraceDonor)} {masks : RankMasks} {maxLevel : Nat}
    (hc : checkAll rows certs = true)
    (hrank : CappedRankLocalSound rows masks maxLevel) (hfull : FullRankMask rows masks maxLevel)
    (hmax : 5 ≤ maxLevel) {n : RankedNode} (hn : LeastRank rows masks maxLevel n) :
    ∃ m : RankedNode, LeastRank rows masks maxLevel m ∧ BoundedRel rows n m := by
  let row := canonicalRow rows n.node.id
  have hnode := hn.1.1
  have hgood : CappedRankGood row masks n.level n.node.a n.node.b n.node.ratio n.node.x := by
    by_cases hmon : monitoredRow row = true
    · exact hrank n.node.id hnode.1 hmon n.level hn.1.2.1 hn.1.2.2.1
        n.node.a n.node.b n.node.ratio n.node.x hnode.2.1 (hn.1.2.2.2 hmon)
    · obtain ⟨tree,_,ht⟩ := checkAll_row hc hnode.1
      obtain ⟨d,q,k,H,hcap⟩ := ordinary_tree_length_sound ht hnode.2.1 hnode.2.2
        hnode.2.1.1 hnode.2.1.2.1
      have hf := Bool.eq_false_iff.mpr hmon
      refine ⟨d,q,k,H,?_,?_⟩
      · have he := hn.2.2 hf
        unfold rankLengthCap
        rw [he]
        omega
      · intro hkeep
        have hfalse := row_not_monitored_no_keep (d := d) hf
        rw [hfalse] at hkeep
        contradiction
  obtain ⟨d,q,k,hg,hcap,hLower⟩ := hgood
  have hg' := hg
  unfold GoodAt at hg'
  obtain ⟨hi,hj,hk1,hk2,hL,hR,hp,hS1,hS2,hlo,hhi,hrow,hql,hqh,he⟩ := hg'
  let l := actualAxis row.i d.left d.i n.node.a
  let t := actualAxis row.j d.right d.j n.node.b
  let ratio := n.node.ratio*(t.2-t.1)/(l.2-l.1)
  let mnode : Node := ⟨childId row d k,nextShapeL d n.node.a n.node.b k,
    nextShapeR d n.node.a n.node.b k,if k<0 then ratio else 1/ratio,
    if actualFlip row d k then 1-q else q⟩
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
  have hchoose : ∃ lev : Nat, LeastRank rows masks maxLevel ⟨mnode,lev⟩ ∧
      (keepsCycle row d = true → lev + cost d ≤ n.level ∧ lev < n.level) := by
    by_cases hkeep : keepsCycle row d = true
    · obtain ⟨hpos,hless,p,hp,hpl,hph⟩ := hLower hkeep
      have hmon := kept_landing_monitored (n := n) hnode.1 hg hkeep
      have hcov : Covers (canonicalNeed (masks (n.level-cost d)) mnode.id) mnode.x := by
        refine ⟨((p.1:Rat)/208,(p.2:Rat)/208),?_,?_⟩
        · apply List.mem_map.mpr
          exact ⟨p,hp,rfl⟩
        · unfold Contains
          simp only [Rat.cast_div,Rat.cast_natCast,Rat.cast_ofNat]
          exact ⟨hpl,hph⟩
      obtain ⟨m,hm,hle,hmLeast⟩ := choose_least_rank hmnode hpos
        (hless.le.trans hn.1.2.2.1) hmon hcov
      have hm' : m = ⟨mnode,m.level⟩ := by cases m; simp_all
      refine ⟨m.level,hm' ▸ hmLeast,fun _ => ?_⟩
      omega
    · obtain ⟨m,hm,hmLeast⟩ := choose_reset_rank hmnode (by omega : 0 < maxLevel) hfull
      have hm' : m = ⟨mnode,m.level⟩ := by cases m; simp_all
      exact ⟨m.level,hm' ▸ hmLeast,fun H => False.elim (hkeep H)⟩
  obtain ⟨lev,hmLeast,hcost⟩ := hchoose
  exact ⟨⟨mnode,lev⟩,hmLeast,d,q,k,hg,hcap,rfl,rfl,rfl,rfl,rfl,hcost⟩

theorem infinite_least_rank {rows : Array (List (Nat × Nat))}
    {certs : Array (CoverTree TraceDonor)} {masks : RankMasks} {maxLevel : Nat}
    (hc : checkAll rows certs = true)
    (hrank : CappedRankLocalSound rows masks maxLevel) (hfull : FullRankMask rows masks maxLevel)
    (hmax : 5 ≤ maxLevel) {n : RankedNode} (hn : LeastRank rows masks maxLevel n) :
    ∃ seq : Nat → RankedNode, seq 0 = n ∧
      (∀ k, LeastRank rows masks maxLevel (seq k)) ∧
      (∀ k, BoundedRel rows (seq k) (seq (k+1))) := by
  classical
  let next (p : {n : RankedNode // LeastRank rows masks maxLevel n}) :
      {n : RankedNode // LeastRank rows masks maxLevel n} :=
    ⟨Classical.choose (least_rank_next hc hrank hfull hmax p.property),
      (Classical.choose_spec (least_rank_next hc hrank hfull hmax p.property)).1⟩
  let f : Nat → {n : RankedNode // LeastRank rows masks maxLevel n} :=
    Nat.rec ⟨n,hn⟩ (fun _ p => next p)
  exact ⟨fun k => (f k).val,rfl,fun k => (f k).property,
    fun k => (Classical.choose_spec (least_rank_next hc hrank hfull hmax (f k).property)).2⟩

#print axioms infinite_least_rank
#print axioms least_rank_next
#print axioms boundedRel_to_rel
#print axioms kept_landing_monitored
#print axioms capped_rank_tree_sound
#print axioms capped_first_rank_local
#print axioms choose_least_rank
#print axioms choose_reset_rank
#print axioms ordinary_tree_length_sound
end Berstein.HazelRankPilot
