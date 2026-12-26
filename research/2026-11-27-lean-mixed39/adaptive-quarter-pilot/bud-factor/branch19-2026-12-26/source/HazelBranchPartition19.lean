import HazelBranch19

/-! Pure finite checks for the rank partition. A ranked row can be
replayed just once for each newly earned band. The checks prove
cumulative mask validity, monotonicity, coverage by earlier accepted
bands (including closed endpoints), and coverage of the ordinary
monitored rows at rank 19. They do not assume the emitter is sound. -/
namespace Berstein.HazelBranch19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.HazelRankPilot (RankMasks MasksMono RankedNode)

abbrev Runs := List (Nat × Nat)
abbrev Rows := Array Runs
abbrev RankArray := Array Rows

structure RankPack where
  cumulative : RankArray
  first : RankArray

def rowCount : Nat := 1478232

def packMasks (p : RankPack) : RankMasks := fun l =>
  if l = 0 then #[] else p.cumulative[min l 19]?.getD #[]

def packFirst (p : RankPack) (l : Nat) : Rows :=
  if l = 0 then #[] else p.first[min l 19]?.getD #[]

def runContains (p q : Nat × Nat) : Bool :=
  decide (q.1 ≤ p.1 ∧ p.2 ≤ q.2)

def runsSubsumed (xs ys : Runs) : Bool :=
  xs.all (fun p => ys.any (runContains p))

def runsDisjoint (xs ys : Runs) : Bool :=
  xs.all (fun p => ys.all (fun q => decide (p.2 ≤ q.1 ∨ q.2 ≤ p.1)))

def toBands (xs : Runs) : List Band :=
  xs.map fun (a,b) => ((a:Rat)/208,(b:Rat)/208)

def stepRowCheck (old new gain : Runs) : Bool :=
  runsSubsumed old new && runsSubsumed gain new &&
    runsDisjoint old gain &&
    (residual (toBands new) (toBands old ++ toBands gain)).isEmpty

def sizesCheck (p : RankPack) : Bool :=
  (List.range 20).all fun l =>
    decide ((packMasks p l).size ≤ rowCount ∧ (packFirst p l).size ≤ rowCount) &&
      validRows (packMasks p l) && validRows (packFirst p l)

def stepCheck (p : RankPack) (rows : Rows) : Bool :=
  (List.range 19).all fun l => (List.range rowCount).all fun id =>
    let old := (packMasks p l)[id]?.getD []
    let new := (packMasks p (l+1))[id]?.getD []
    let gain := (packFirst p (l+1))[id]?.getD []
    let base := rows[id]?.getD []
    stepRowCheck old new gain &&
      (if monitoredRow (canonicalRow rows id) then runsSubsumed new base
      else new.isEmpty && gain.isEmpty)

def fullCheck (p : RankPack) (rows : Rows) : Bool :=
  (List.range rowCount).all fun id =>
    if monitoredRow (canonicalRow rows id) then
      runsSubsumed (rows[id]?.getD []) ((packMasks p 19)[id]?.getD [])
    else true

def packCheck (p : RankPack) (rows : Rows) : Bool :=
  sizesCheck p && stepCheck p rows && fullCheck p rows

theorem runs_subsumed_sound {xs ys : Runs} (h : runsSubsumed xs ys = true)
    {p : Nat × Nat} (hp : p ∈ xs) :
    ∃ q ∈ ys, q.1 ≤ p.1 ∧ p.2 ≤ q.2 := by
  obtain ⟨q,hq,hc⟩ := List.any_eq_true.mp (List.all_eq_true.mp h p hp)
  exact ⟨q,hq,of_decide_eq_true hc⟩

theorem runs_cover_sound {xs ys : Runs} (h : runsSubsumed xs ys = true)
    {x : ℝ} (hx : Covers (toBands xs) x) : Covers (toBands ys) x := by
  obtain ⟨s,hs,hx⟩ := hx
  obtain ⟨p,hp,rfl⟩ := List.mem_map.mp hs
  obtain ⟨q,hq,hlo,hhi⟩ := runs_subsumed_sound h hp
  refine ⟨((q.1:Rat)/208,(q.2:Rat)/208),List.mem_map.mpr ⟨q,hq,rfl⟩,?_⟩
  unfold Contains at hx ⊢
  simp only [Rat.cast_div,Rat.cast_natCast,Rat.cast_ofNat] at hx ⊢
  constructor
  · exact (div_le_div_of_nonneg_right (by exact_mod_cast hlo) (by norm_num)).trans hx.1
  · exact hx.2.trans (div_le_div_of_nonneg_right (by exact_mod_cast hhi) (by norm_num))

theorem step_row_cover {old new gain : Runs} (h : stepRowCheck old new gain = true)
    {x : ℝ} (hx : Covers (toBands new) x) :
    Covers (toBands old) x ∨ Covers (toBands gain) x := by
  unfold stepRowCheck at h
  have hn := (Bool.and_eq_true_iff.mp h).2
  rcases residual_sound (ds := toBands old ++ toBands gain) hx with H|H
  · obtain ⟨b,hb,hx⟩ := H
    rcases List.mem_append.mp hb with hb|hb
    · exact Or.inl ⟨b,hb,hx⟩
    · exact Or.inr ⟨b,hb,hx⟩
  · have he : residual (toBands new) (toBands old ++ toBands gain) = [] := by simpa using hn
    rw [he] at H
    simp [Covers] at H

theorem pack_masks_sat (p : RankPack) (l : Nat) :
    packMasks p l = packMasks p (min l 19) := by
  by_cases h : l=0
  · simp [h]
  · have h1 : min l 19 ≠ 0 := by omega
    simp [packMasks,h,h1]

theorem pack_sizes_at {p : RankPack} (h : sizesCheck p = true) (l : Nat) :
    (packMasks p l).size ≤ rowCount ∧ validRows (packMasks p l) = true := by
  have H := List.all_eq_true.mp h (min l 19) (List.mem_range.mpr (by omega))
  simp only [Bool.and_eq_true,decide_eq_true_eq] at H
  rw [pack_masks_sat p l]
  exact ⟨H.1.1.1,H.1.2⟩

theorem pack_step_at {p : RankPack} {rows : Rows} (h : stepCheck p rows = true)
    {l id : Nat} (hl : l < 19) (hi : id < rowCount) :
    stepRowCheck ((packMasks p l)[id]?.getD []) ((packMasks p (l+1))[id]?.getD [])
      ((packFirst p (l+1))[id]?.getD []) = true := by
  exact (Bool.and_eq_true_iff.mp
    (List.all_eq_true.mp (List.all_eq_true.mp h l (List.mem_range.mpr hl)) id
      (List.mem_range.mpr hi))).1

theorem pack_mono_upto {p : RankPack} {rows : Rows} (hs : sizesCheck p = true)
    (ht : stepCheck p rows = true) {l u : Nat} (hle : l ≤ u) (hu : u ≤ 19)
    (id : Nat) (a : Nat × Nat) (ha : a ∈ (packMasks p l)[id]?.getD []) :
    ∃ b ∈ (packMasks p u)[id]?.getD [], b.1 ≤ a.1 ∧ a.2 ≤ b.2 := by
  have hi : id < rowCount := by
    by_contra! H
    have hsize := (pack_sizes_at hs l).1
    have hn : (packMasks p l)[id]? = none := Array.getElem?_eq_none (by omega)
    simp [hn] at ha
  induction u,hle using Nat.le_induction with
  | base => exact ⟨a,ha,le_rfl,le_rfl⟩
  | succ u hlu ih =>
    obtain ⟨b,hb,hlo,hhi⟩ := ih (by omega)
    have hc := pack_step_at ht (l:=u) (by omega) hi
    simp only [stepRowCheck,Bool.and_eq_true] at hc
    obtain ⟨c,hc',hclo,hchi⟩ := runs_subsumed_sound hc.1.1.1 hb
    exact ⟨c,hc',hclo.trans hlo,hhi.trans hchi⟩

theorem pack_mono {p : RankPack} {rows : Rows} (hs : sizesCheck p = true)
    (ht : stepCheck p rows = true) : MasksMono (packMasks p) := by
  intro l u hlu id a ha
  rw [pack_masks_sat p l] at ha
  rw [pack_masks_sat p u]
  exact pack_mono_upto hs ht (min_le_min hlu le_rfl) (by omega) id a ha

def FullRankMask (rows : Array (List (Nat × Nat))) (masks : RankMasks)
    (maxLevel : Nat) : Prop :=
  ∀ id < 1478232, monitoredRow (canonicalRow rows id) = true →
    ∀ x : ℝ, Covers (canonicalNeed rows id) x →
      Covers (canonicalNeed (masks maxLevel) id) x

theorem pack_full {p : RankPack} {rows : Rows} (h : fullCheck p rows = true) :
    FullRankMask rows (packMasks p) 19 := by
  intro id hi hmon x hx
  have H := List.all_eq_true.mp h id (List.mem_range.mpr hi)
  simp only [hmon,if_true] at H
  exact runs_cover_sound H hx

/-- The cumulative bands cover no point without an actual first band
of an earlier (or equal) rank: even shared endpoints are handled by
the closed residual soundness theorem. -/
theorem earlier_first_band {p : RankPack} {rows : Rows}
    (ht : stepCheck p rows = true) {id l : Nat} (hi : id < rowCount)
    (hl : l ≤ 19) {x : ℝ} (hx : Covers (canonicalNeed (packMasks p l) id) x) :
    ∃ j, 0 < j ∧ j ≤ l ∧ Covers (canonicalNeed (packFirst p j) id) x := by
  induction l with
  | zero => simp [packMasks,canonicalNeed,Covers] at hx
  | succ l ih =>
    have h := pack_step_at ht (l:=l) (by omega) hi
    rcases step_row_cover h hx with ho|hn
    · obtain ⟨j,hj,hjl,hc⟩ := ih (by omega) ho
      exact ⟨j,hj,by omega,hc⟩
    · exact ⟨l+1,by omega,le_rfl,hn⟩

/-- An actually chosen least rank cannot be an arbitrary reset to a
higher layer. Its point lies in a first band of exactly the chosen
rank. This is the bridge to reach tests that inspect rows present
in the previous residual. -/
def BranchAdmissible (rows : Array (List (Nat × Nat))) (masks : RankMasks)
    (maxLevel : Nat) (n : RankedNode) : Prop :=
  Admissible rows n.node ∧ 0 < n.level ∧ n.level ≤ maxLevel ∧
    (monitoredRow (canonicalRow rows n.node.id) = true →
      Covers (canonicalNeed (masks n.level) n.node.id) n.node.x)

def LeastRank (rows : Array (List (Nat × Nat))) (masks : RankMasks)
    (maxLevel : Nat) (n : RankedNode) : Prop :=
  BranchAdmissible rows masks maxLevel n ∧
    (monitoredRow (canonicalRow rows n.node.id) = true →
      ∀ l, 0 < l → l < n.level →
        ¬ Covers (canonicalNeed (masks l) n.node.id) n.node.x) ∧
    (monitoredRow (canonicalRow rows n.node.id) = false → n.level = maxLevel)

theorem least_rank_in_first_band {p : RankPack} {rows : Rows}
    (ht : stepCheck p rows = true) {n : RankedNode}
    (hn : LeastRank rows (packMasks p) 19 n)
    (hm : monitoredRow (canonicalRow rows n.node.id) = true) :
    Covers (canonicalNeed (packFirst p n.level) n.node.id) n.node.x := by
  have hi : n.node.id < rowCount := hn.1.1.1
  obtain ⟨j,hj,hjl,hx⟩ := earlier_first_band ht hi hn.1.2.2.1 (hn.1.2.2.2 hm)
  have h13 : n.level ≤ 19 := hn.1.2.2.1
  have hc := pack_step_at ht (l:=j-1) (by omega) hi
  have hj' : j-1+1 = j := by omega
  rw [hj'] at hc
  simp only [stepRowCheck,Bool.and_eq_true] at hc
  have hxmask : Covers (canonicalNeed (packMasks p j) n.node.id) n.node.x :=
    runs_cover_sound hc.1.1.2 hx
  have he : j = n.level := by
    by_contra hne
    exact hn.2.1 hm j hj (by omega) hxmask
  simpa only [he] using hx

#print axioms least_rank_in_first_band

/-- Each actual first-band tree is checked against its exact
newly earned target, never merely against an arbitrary chosen subset. -/
def AllFirstTrees (p : RankPack) (rows : Rows) : Prop :=
  ∀ id < rowCount, monitoredRow (canonicalRow rows id) = true →
    ∀ j, 0 < j → j ≤ 19 →
      (canonicalNeed (packFirst p j) id).isEmpty = false →
      ∃ tree : CoverTree TraceDonor,
        check (cappedRankDonor (canonicalRow rows id) (packMasks p) j)
          (canonicalBox (canonicalRow rows id) id) (canonicalNeed (packFirst p j) id) tree = true

theorem first_trees_to_cover {p : RankPack} {rows : Rows}
    (ht : stepCheck p rows = true) (h : AllFirstTrees p rows) :
    CappedFirstRankCovers rows (packMasks p) 19 := by
  intro id hi hmon l hl hmax x hx
  obtain ⟨j,hj,hjl,hxj⟩ := earlier_first_band ht hi hmax hx
  have he : (canonicalNeed (packFirst p j) id).isEmpty = false := by
    obtain ⟨b,hb,_⟩ := hxj
    cases H : canonicalNeed (packFirst p j) id <;> simp_all
  obtain ⟨tree,htree⟩ := h id hi hmon j hj (hjl.trans hmax) he
  exact ⟨j,canonicalNeed (packFirst p j) id,tree,hj,hjl,hxj,htree⟩

theorem pack_rank_sound {p : RankPack} {rows : Rows}
    (hc : packCheck p rows = true) (htrees : AllFirstTrees p rows) :
    CappedRankLocalSound rows (packMasks p) 19 ∧ FullRankMask rows (packMasks p) 19 := by
  obtain ⟨ht,hfull⟩ := Bool.and_eq_true_iff.mp hc
  obtain ⟨hsize,hsteps⟩ := Bool.and_eq_true_iff.mp ht
  exact ⟨capped_first_rank_local (pack_mono hsize hsteps)
      (fun l => (pack_sizes_at hsize l).2) (first_trees_to_cover hsteps htrees),
    pack_full hfull⟩

#print axioms runs_cover_sound
#print axioms step_row_cover
#print axioms pack_mono
#print axioms earlier_first_band
#print axioms pack_rank_sound
end Berstein.HazelBranch19
