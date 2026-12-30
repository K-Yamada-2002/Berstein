import HazelSparseCensus19

/-! The streaming complement replay materializes one rank of residual
rows as a dense array. The sparse candidate checker can use a hash
lookup built from the same ordered records instead. The two last-write
lookups agree exactly, including absent rows and shared endpoints. -/
namespace Berstein.HazelResidualArrayBridge19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelSparseCensus19
open Berstein.HazelResidualCensusSound19 Berstein.HazelFiniteChecks19 Berstein.HazelChosenCutJoin19

set_option maxHeartbeats 2000000

def rankArrayStep (rank : Nat) (a : Rows) (v : ResidualRecord) : Rows :=
  if h : v.rank=rank ∧ v.row<a.size then a.set v.row v.runs h.2 else a

def residualArray (rank : Nat) (records : List ResidualRecord) : Rows :=
  records.foldl (rankArrayStep rank) (Array.replicate rowCount [])

/-- The validated IO parser uses set! on an in-range row. This is
exactly the corresponding step of the dense fold, not an
assumption that an arbitrary mutable array has the right values. -/
theorem rankArrayStep_parser_set {r : Nat} {a : Rows} {v : ResidualRecord}
    (hr : v.rank=r) (hb : v.row<a.size) :
    rankArrayStep r a v = a.set! v.row v.runs := by
  simp [rankArrayStep,hr,hb,Array.set!_eq_setIfInBounds,Array.setIfInBounds]

theorem rankArrayStep_other {r : Nat} {a : Rows} {v : ResidualRecord}
    (hr : v.rank≠r) : rankArrayStep r a v=a := by
  simp [rankArrayStep,hr]

theorem rankArrayStep_size (r : Nat) (a : Rows) (v : ResidualRecord) :
    (rankArrayStep r a v).size=a.size := by
  unfold rankArrayStep
  split <;> simp

/-- Dense absent rows are empty, whereas the sparse absent lookup is
none. The equality is therefore of the effective run lists. -/
theorem rankArrayStep_getD {r id : Nat} {a : Rows}
    {v : ResidualRecord} {m : ResidualMap}
    (ha : a.size=rowCount) (hv : v.row<rowCount)
    (hlookup : (a[id]?).getD [] = (m[(r,id)]?).getD []) :
    ((rankArrayStep r a v)[id]?).getD [] =
      ((m.insert v.key v.runs)[(r,id)]?).getD [] := by
  by_cases hkey : v.key=(r,id)
  · have hr : v.rank=r := congrArg Prod.fst hkey
    have hi : v.row=id := congrArg Prod.snd hkey
    have hrow : v.row<a.size := by omega
    have hirow : id<a.size := by omega
    simp [rankArrayStep,hr,hi,hirow,hkey]
  · by_cases hr : v.rank=r
    · have hrow : v.row<a.size := by omega
      have hi : v.row≠id := by
        intro hi
        exact hkey (by simp [ResidualRecord.key,hr,hi])
      rw [rankArrayStep,dif_pos ⟨hr,hrow⟩,Array.getElem?_set]
      simp [hi,Std.HashMap.getElem?_insert,hkey,hlookup]
    · simp [rankArrayStep,hr,Std.HashMap.getElem?_insert,hkey,hlookup]

theorem rank_array_map_fold (records : List ResidualRecord) (r id : Nat)
    (a : Rows) (m : ResidualMap)
    (ha : a.size=rowCount)
    (hb : ∀ v∈records, v.row<rowCount)
    (hlookup : (a[id]?).getD [] = (m[(r,id)]?).getD []) :
    ((records.foldl (rankArrayStep r) a)[id]?).getD [] =
      ((records.foldl (fun m v => m.insert v.key v.runs) m)[(r,id)]?).getD [] := by
  induction records generalizing a m with
  | nil => exact hlookup
  | cons v vs ih =>
    rw [List.foldl_cons,List.foldl_cons]
    exact ih _ _ ((rankArrayStep_size r a v).trans ha)
      (fun w hw => hb w (List.mem_cons_of_mem _ hw))
      (rankArrayStep_getD ha (hb v (by simp)) hlookup)

theorem residual_array_matches_sparse {records : List ResidualRecord} (r id : Nat)
    (hb : ∀ v∈records, v.row<rowCount) :
    ((residualArray r records)[id]?).getD [] = sparseMissing records r id := by
  change ((records.foldl (rankArrayStep r) (Array.replicate rowCount []))[id]?).getD [] =
    ((records.foldl (fun m v => m.insert v.key v.runs) ({} : ResidualMap))[(r,id)]?).getD []
  apply rank_array_map_fold _ _ _ _ _
  · simp
  · exact hb
  · simp [Array.getElem?_replicate]
    split <;> rfl

def residualRankArrayCheck (rows current missing : Rows) : Bool :=
  (List.range rowCount).all fun id =>
    if monitoredRow (canonicalRow rows id) then
      stepRowCheck (current[id]?.getD []) (rows[id]?.getD []) (missing[id]?.getD [])
    else (missing[id]?.getD []).isEmpty

/-- All rank-local dense complement checks imply exactly the sparse
lookup premise of the complete checker, not a separate residual
table that might omit records. -/
theorem residual_rows_of_rank_arrays {p : RankPack} {rows : Rows}
    {records : List ResidualRecord} (hb : ∀ v∈records, v.row<rowCount)
    (hc : ∀ r, 5≤r → r≤19 →
      residualRankArrayCheck rows (packMasks p r) (residualArray r records)=true) :
    ResidualRows p rows (sparseMissing records) := by
  intro r id h5 h19 hid hm
  have H := List.all_eq_true.mp (hc r h5 h19) id (List.mem_range.mpr hid)
  simp only [hm,if_true,residual_array_matches_sparse r id hb] at H
  exact H

#print axioms rankArrayStep_parser_set
#print axioms residual_array_matches_sparse
#print axioms residual_rows_of_rank_arrays
end Berstein.HazelResidualArrayBridge19
