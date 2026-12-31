import HazelGridWriteOnce19
import HazelResidualArrayBridge19

/-! Both native readers consume the identical sorted first-band records.
The rank-local reader writes the entire run list into its rank/row slot;
the recursive reader writes the corresponding atoms into the byte grid.
The following bridge uses the same record list for the two interpretations.
No materialized list of all atom writes is required by the runtime. -/
namespace Berstein.HazelFirstRecordGrid19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelProtectRecursive19 Berstein.HazelGridSpec19
open Berstein.HazelGridWriteOnce19 Berstein.HazelSparseCensus19
open Berstein.HazelFiniteChecks19 Berstein.HazelResidualArrayBridge19
set_option maxRecDepth 50000
set_option maxHeartbeats 4000000

abbrev FirstRecord := ResidualRecord

def recordWrites (v : FirstRecord) : List Entry :=
  v.runs.flatMap fun (a,b) =>
    (List.range' a (b-a)).map fun z => (v.row*208+z,v.rank)

def firstRecordWrites (vs : List FirstRecord) : List Entry :=
  vs.flatMap recordWrites

theorem record_atom_mem {v : FirstRecord} {z : Nat}
    (ha : atomIn v.runs z=true) :
    (v.row*208+z,v.rank)∈recordWrites v := by
  obtain ⟨ab,hab,hzab⟩ := List.any_eq_true.mp ha
  have H := of_decide_eq_true hzab
  apply List.mem_flatMap.mpr
  refine ⟨ab,hab,?_⟩
  apply List.mem_map.mpr
  refine ⟨z,?_,rfl⟩
  apply List.mem_range'.mpr
  exact ⟨z-ab.1,by omega,by omega⟩

/-- A successful first-band lookup after the rank-local set! fold either
was already present in the initial array or came from an actual write. -/
theorem rank_array_atom_source (vs : List FirstRecord) (r id z : Nat)
    (a : Rows)
    (h : atomIn (((vs.foldl (rankArrayStep r) a)[id]?).getD []) z=true) :
    atomIn (a[id]?.getD []) z=true ∨
      ∃ v∈vs, v.rank=r ∧ v.row=id ∧ atomIn v.runs z=true := by
  induction vs generalizing a with
  | nil => exact Or.inl h
  | cons v vs ih =>
    rw [List.foldl_cons] at h
    rcases ih _ h with hnow | ⟨w,hw,hr,hi,ha⟩
    · by_cases hv : v.rank=r ∧ v.row<a.size
      · rw [rankArrayStep,dif_pos hv,Array.getElem?_set] at hnow
        by_cases he : v.row=id
        · rw [if_pos he] at hnow
          exact Or.inr ⟨v,List.mem_cons_self, hv.1,he,by simpa using hnow⟩
        · rw [if_neg he] at hnow
          exact Or.inl hnow
      · exact Or.inl (by simpa [rankArrayStep,hv] using hnow)
    · exact Or.inr ⟨w,List.mem_cons_of_mem _ hw,hr,hi,ha⟩

theorem first_record_array_atom_mem {vs : List FirstRecord} {r id z : Nat}
    (h : atomIn ((residualArray r vs)[id]?.getD []) z=true) :
    (id*208+z,r)∈firstRecordWrites vs := by
  unfold residualArray at h
  rcases rank_array_atom_source vs r id z _ h with hn | ⟨v,hv,hr,hi,ha⟩
  · have he : (Array.replicate rowCount ([] : Runs))[id]?.getD [] = [] := by
      simp [Array.getElem?_replicate]
      split <;> rfl
    simp [he,atomIn] at hn
  · exact List.mem_flatMap.mpr ⟨v,hv,by simpa only [hr,hi] using record_atom_mem ha⟩

theorem first_record_grid_exact {p : RankPack} {d e : ByteArray}
    {vs : List FirstRecord}
    (hfirst : ∀ r id, id<rowCount → 0<r → r≤19 →
      (packFirst p r)[id]?.getD []=(residualArray r vs)[id]?.getD [])
    (hfill : fill d (firstRecordWrites vs)=some e)
    (hsize : d.size=rowCount*208) (hrange : ∀ i, i<d.size → d[i]!.toNat≤19) :
    FirstGridExact p (effectiveBytes e) := by
  apply grid_write_once_exact hfill hsize hrange
  intro id z r hi hz hr h19 ha
  exact first_record_array_atom_mem (by simpa only [hfirst r id hi hr h19] using ha)

theorem first_record_writes_append (a b : List FirstRecord) :
    firstRecordWrites (a++b)=firstRecordWrites a++firstRecordWrites b := by
  simp [firstRecordWrites]

theorem fill_record_append (d : ByteArray) (a b : List FirstRecord) :
    fill d (firstRecordWrites (a++b))=
      (fill d (firstRecordWrites a)).bind (fun x => fill x (firstRecordWrites b)) := by
  rw [first_record_writes_append,fill_append]

#print axioms rank_array_atom_source
#print axioms first_record_grid_exact
#print axioms fill_record_append
end Berstein.HazelFirstRecordGrid19
