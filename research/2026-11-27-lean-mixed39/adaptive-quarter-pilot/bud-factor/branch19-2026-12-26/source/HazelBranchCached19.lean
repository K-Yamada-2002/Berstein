import HazelBranchPartition19
import HazelCachedCheck

/-! The rank checker reuses the proof-carrying ordinary axis cache.
Only the pure cached checker's equality to cappedRankDonor is used
in soundness; the cache's implementation cannot enlarge the result. -/
namespace Berstein.HazelBranch19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree
open Berstein.HazelRankPilot (RankMasks)

def cappedCachedDonor (row : RowData) (masks : RankMasks) (level : Nat)
    (box : Box) (don : Donated TraceDonor) (c : AxisCache) : Bool × AxisCache :=
  let (ok,c') := checkCachedDonor row box don c
  (ok && rankBandCheck row masks level don.certificate &&
    decide (don.certificate.left.length+don.certificate.right.length ≤ min 8 (level+3)),c')

theorem cappedCachedDonor_eq (row : RowData) (masks : RankMasks) (level : Nat)
    (box : Box) (don : Donated TraceDonor) (c : AxisCache) :
    (cappedCachedDonor row masks level box don c).1 = cappedRankDonor row masks level box don := by
  simp [cappedCachedDonor,cappedRankDonor,checkCachedDonor_eq]

def cappedCachedList (row : RowData) (masks : RankMasks) (level : Nat) (b : Box) :
    List (Donated TraceDonor) → AxisCache → Bool × AxisCache
  | [], c => (true,c)
  | d::ds, c =>
    let (ok,c1) := cappedCachedDonor row masks level b d c
    if ok then cappedCachedList row masks level b ds c1 else (false,c1)

theorem cappedCachedList_eq (row : RowData) (masks : RankMasks) (level : Nat)
    (b : Box) (ds : List (Donated TraceDonor)) (c : AxisCache) :
    (cappedCachedList row masks level b ds c).1 = ds.all (cappedRankDonor row masks level b) := by
  induction ds generalizing c with
  | nil => rfl
  | cons d ds ih =>
    simp only [cappedCachedList,List.all_cons]
    split <;> rename_i h
    · rw [ih,← cappedCachedDonor_eq row masks level b d c,h]
      simp
    · rw [← cappedCachedDonor_eq row masks level b d c]
      simp [h]

def cappedCachedTree (row : RowData) (masks : RankMasks) (level : Nat) (b : Box)
    (need : List Band) : CoverTree TraceDonor → AxisCache → Bool × AxisCache
  | .leaf ds,c =>
    let (ok,c1) := cappedCachedList row masks level b ds c
    (ok && (residual need (ds.map Donated.band)).isEmpty,c1)
  | .split ds ax k l r,c =>
    let rem := residual need (ds.map Donated.band)
    let kids := splitBox b ax k
    let (ok,c1) := cappedCachedList row masks level b ds c
    let (left,c2) := cappedCachedTree row masks level kids.1 rem l c1
    let (right,c3) := cappedCachedTree row masks level kids.2 rem r c2
    (ok && left && right,c3)

theorem cappedCachedTree_eq (row : RowData) (masks : RankMasks) (level : Nat)
    (b : Box) (need : List Band) (tree : CoverTree TraceDonor) (c : AxisCache) :
    (cappedCachedTree row masks level b need tree c).1 =
      check (cappedRankDonor row masks level) b need tree := by
  induction tree generalizing b need c with
  | leaf ds =>
    simp only [cappedCachedTree,check,cappedCachedList_eq]
  | split ds ax k l r ihl ihr =>
    simp only [cappedCachedTree,check,cappedCachedList_eq,ihl,ihr]

def firstIds (p : RankPack) (level : Nat) : List Nat :=
  (List.range rowCount).filter fun id => !(canonicalNeed (packFirst p level) id).isEmpty

def FirstRowAccepted (p : RankPack) (rows : Rows) (level id : Nat) : Prop :=
  ∃ tree : CoverTree TraceDonor,
    check (cappedRankDonor (canonicalRow rows id) (packMasks p) level)
      (canonicalBox (canonicalRow rows id) id) (canonicalNeed (packFirst p level) id) tree = true

def rankIdPartitionCheck (p : RankPack) (level : Nat) (batches : List (List Nat)) : Bool :=
  batches.flatten.mergeSort == firstIds p level

theorem first_partition_to_row {p : RankPack} {rows : Rows} {level : Nat}
    (batches : List (List Nat)) (hp : rankIdPartitionCheck p level batches = true)
    (ha : ∀ ids ∈ batches, ∀ id ∈ ids, FirstRowAccepted p rows level id)
    {id : Nat} (hi : id < rowCount) (he : (canonicalNeed (packFirst p level) id).isEmpty = false) :
    FirstRowAccepted p rows level id := by
  have H : batches.flatten.mergeSort = firstIds p level := by simpa [rankIdPartitionCheck] using hp
  have hm : id ∈ firstIds p level := by
    unfold firstIds
    exact List.mem_filter.mpr ⟨List.mem_range.mpr hi,by simp [he]⟩
  rw [← H] at hm
  have hflat : id ∈ batches.flatten := List.mem_mergeSort.mp hm
  obtain ⟨ids,hids,hid⟩ := List.mem_flatten.mp hflat
  exact ha ids hids id hid

theorem all_first_from_partitions {p : RankPack} {rows : Rows}
    (batches : Nat → List (List Nat))
    (hp : ∀ level, 0 < level → level ≤ 19 → rankIdPartitionCheck p level (batches level) = true)
    (ha : ∀ level, 0 < level → level ≤ 19 →
      ∀ ids ∈ batches level, ∀ id ∈ ids, FirstRowAccepted p rows level id) :
    AllFirstTrees p rows := by
  intro id hi hm level hl hu he
  exact first_partition_to_row (batches level) (hp level hl hu) (ha level hl hu) hi he

#print axioms cappedCachedTree_eq
#print axioms all_first_from_partitions
end Berstein.HazelBranch19
