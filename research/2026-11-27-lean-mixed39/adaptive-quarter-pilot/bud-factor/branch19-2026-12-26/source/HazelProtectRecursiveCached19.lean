import HazelProtectRecursive19

namespace Berstein.HazelProtectRecursive19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.HazelBranch19 Berstein.HazelDuties35
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

theorem checkLong8_eq (row : RowData) (box : Box) (don : Donated TraceDonor) :
    checkDonorLong 8 row box don = checkDonor row box don := by
  apply Bool.eq_iff_iff.mpr
  unfold checkDonorLong checkDonor
  simp only [Bool.and_eq_true,decide_eq_true_eq]
  constructor <;> intro h <;> aesop (add safe (by omega))

def cachedRecDonor (grid : RankGrid) (accepted : JobKey → Bool)
    (flags : Berstein.HazelProtectOne19.Flags) (row : RowData) (rank : Nat) (ps : List Duty)
    (box : Box) (don : Donated TraceDonor) (c : AxisCache) : Bool × AxisCache :=
  let (ok,c') := checkCachedDonor row box don c
  let d := don.certificate
  (ok && decide (follow row d<rank) &&
    (List.range (d.last-d.first+1).toNat).all (fun j =>
      checkChild grid accepted flags row rank ps d (d.first+j)),c')

theorem cachedRecDonor_eq (grid : RankGrid) (accepted : JobKey → Bool)
    (flags : Berstein.HazelProtectOne19.Flags) (row : RowData) (rank : Nat) (ps : List Duty)
    (box : Box) (don : Donated TraceDonor) (c : AxisCache) :
    (cachedRecDonor grid accepted flags row rank ps box don c).1 =
    checkRecursive 8 grid accepted flags row rank ps box don := by
  simp [cachedRecDonor,checkRecursive,checkCachedDonor_eq,checkLong8_eq]

def cachedRecList (grid : RankGrid) (accepted : JobKey → Bool)
    (flags : Berstein.HazelProtectOne19.Flags) (row : RowData) (rank : Nat) (ps : List Duty)
    (b : Box) : List (Donated TraceDonor) → AxisCache → Bool × AxisCache
  | [], c => (true,c)
  | d::ds, c =>
    let (ok,c1) := cachedRecDonor grid accepted flags row rank ps b d c
    if ok then cachedRecList grid accepted flags row rank ps b ds c1 else (false,c1)

theorem cachedRecList_eq (grid : RankGrid) (accepted : JobKey → Bool)
    (flags : Berstein.HazelProtectOne19.Flags) (row : RowData) (rank : Nat) (ps : List Duty)
    (b : Box) (ds : List (Donated TraceDonor)) (c : AxisCache) :
    (cachedRecList grid accepted flags row rank ps b ds c).1 =
      ds.all (checkRecursive 8 grid accepted flags row rank ps b) := by
  induction ds generalizing c with
  | nil => rfl
  | cons d ds ih =>
    simp only [cachedRecList,List.all_cons]
    split <;> rename_i h
    · rw [ih,← cachedRecDonor_eq grid accepted flags row rank ps b d c,h]
      simp
    · rw [← cachedRecDonor_eq grid accepted flags row rank ps b d c]
      simp [h]

def cachedRecTree (grid : RankGrid) (accepted : JobKey → Bool)
    (flags : Berstein.HazelProtectOne19.Flags) (row : RowData) (rank : Nat) (ps : List Duty)
    (b : Box) (need : List Band) : CoverTree TraceDonor → AxisCache → Bool × AxisCache
  | .leaf ds,c =>
    let (ok,c1) := cachedRecList grid accepted flags row rank ps b ds c
    (ok && (residual need (ds.map Donated.band)).isEmpty,c1)
  | .split ds ax k l r,c =>
    let rem := residual need (ds.map Donated.band)
    let kids := splitBox b ax k
    let (ok,c1) := cachedRecList grid accepted flags row rank ps b ds c
    let (left,c2) := cachedRecTree grid accepted flags row rank ps kids.1 rem l c1
    let (right,c3) := cachedRecTree grid accepted flags row rank ps kids.2 rem r c2
    (ok && left && right,c3)

theorem cachedRecTree_eq (grid : RankGrid) (accepted : JobKey → Bool)
    (flags : Berstein.HazelProtectOne19.Flags) (row : RowData) (rank : Nat) (ps : List Duty)
    (b : Box) (need : List Band) (tree : CoverTree TraceDonor) (c : AxisCache) :
    (cachedRecTree grid accepted flags row rank ps b need tree c).1 =
      check (checkRecursive 8 grid accepted flags row rank ps) b need tree := by
  induction tree generalizing b need c with
  | leaf ds => simp only [cachedRecTree,check,cachedRecList_eq]
  | split ds ax k l r ihl ihr => simp only [cachedRecTree,check,cachedRecList_eq,ihl,ihr]

#print axioms checkLong8_eq
#print axioms cachedRecTree_eq
end Berstein.HazelProtectRecursive19
