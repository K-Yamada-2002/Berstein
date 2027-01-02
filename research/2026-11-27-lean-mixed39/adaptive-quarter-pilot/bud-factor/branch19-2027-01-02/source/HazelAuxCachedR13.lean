import HazelAuxDonorR13
import HazelLongRecursiveCached19

/-! Cache only the already-proved old auxiliary axis evaluations.
The R13 legal transition and NEW row lookup are checked freshly.
Every cached result is definitionally equivalent to the pure checker. -/
namespace Berstein.HazelAuxCachedR13
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.HazelAuxDonorR13
open Berstein.HazelAuxGraphR13 Berstein.HazelProtectRecursive19

def cachedAuxDonor (row : RowData) (box : Box) (don : Donated TraceDonor)
    (c : AxisCache) : Bool × AxisCache :=
  let d := don.certificate
  let (ok,c') := checkCachedDonorLong 8 (mappedRow row) box ⟨don.band,mappedDonor d⟩ c
  (row.i<56 && row.j<56 && auxLegal row.i d.left d.i && auxLegal row.j d.right d.j &&
    ok && (List.range (d.last-d.first+1).toNat).all (fun k => auxTableCheck row d (d.first+k)),c')

theorem cached_aux_donor_eq (row : RowData) (box : Box) (d : Donated TraceDonor) (c : AxisCache) :
    (cachedAuxDonor row box d c).1=checkAuxDonor row box d := by
  unfold cachedAuxDonor checkAuxDonor
  simp only [checkCachedDonorLong_eq]

def cachedAuxList (row : RowData) (b : Box) : List (Donated TraceDonor) → AxisCache → Bool × AxisCache
  | [],c => (true,c)
  | d::ds,c =>
    let (ok,c1) := cachedAuxDonor row b d c
    if ok then cachedAuxList row b ds c1 else (false,c1)

theorem cached_aux_list_eq (row : RowData) (b : Box) (ds : List (Donated TraceDonor)) (c : AxisCache) :
    (cachedAuxList row b ds c).1=ds.all (checkAuxDonor row b) := by
  induction ds generalizing c with
  | nil => rfl
  | cons d ds ih =>
    simp only [cachedAuxList,List.all_cons]
    split <;> rename_i h
    · rw [ih,← cached_aux_donor_eq row b d c,h]
      simp
    · rw [← cached_aux_donor_eq row b d c]
      simp [h]

def cachedAuxTree (row : RowData) (b : Box) (need : List Band) :
    CoverTree TraceDonor → AxisCache → Bool × AxisCache
  | .leaf ds,c =>
    let (ok,c1) := cachedAuxList row b ds c
    (ok && (residual need (ds.map Donated.band)).isEmpty,c1)
  | .split ds ax k l r,c =>
    let rem := residual need (ds.map Donated.band)
    let kids := splitBox b ax k
    let (ok,c1) := cachedAuxList row b ds c
    let (left,c2) := cachedAuxTree row kids.1 rem l c1
    let (right,c3) := cachedAuxTree row kids.2 rem r c2
    (ok && left && right,c3)

theorem cached_aux_tree_eq (row : RowData) (b : Box) (need : List Band)
    (tree : CoverTree TraceDonor) (c : AxisCache) :
    (cachedAuxTree row b need tree c).1=check (checkAuxDonor row) b need tree := by
  induction tree generalizing b need c with
  | leaf ds => simp [cachedAuxTree,check,cached_aux_list_eq]
  | split ds ax k l r ihl ihr =>
    simp only [cachedAuxTree,check,cached_aux_list_eq,ihl,ihr]

#print axioms cached_aux_donor_eq
#print axioms cached_aux_tree_eq
end Berstein.HazelAuxCachedR13
