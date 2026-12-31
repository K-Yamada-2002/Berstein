import HazelFiniteChecks19
import Init.Data.ByteArray.Lemmas

/-! The recursive replay's dense byte grid is populated by checked
write-once updates. This lemma makes the exact relationship between the
input records and the final rank lookup explicit. It does not allocate a
list of all 194 million atoms at runtime: the fold is a semantic model
of the streamed updates. -/
namespace Berstein.HazelGridWriteOnce19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelProtectRecursive19 Berstein.HazelGridSpec19
open Berstein.HazelFiniteChecks19
set_option maxRecDepth 50000
set_option maxHeartbeats 4000000

abbrev Entry := Nat × Nat

def writeOnce (data : ByteArray) (v : Entry) : Option ByteArray :=
  if v.1<data.size ∧ 0<v.2 ∧ v.2≤19 ∧ data[v.1]! = 0 then
    some (data.set! v.1 v.2.toUInt8)
  else none

def fill : ByteArray → List Entry → Option ByteArray
  | data, [] => some data
  | data, v::vs => (writeOnce data v).bind (fun d => fill d vs)

theorem writeOnce_sound {d e : ByteArray} {v : Entry} (h : writeOnce d v=some e) :
    e.size=d.size ∧ e[v.1]!.toNat=v.2 ∧ 0<v.2 ∧ v.2≤19 ∧
    (∀ i, i≠v.1 → e[i]! = d[i]!) ∧ d[v.1]! = 0 := by
  unfold writeOnce at h
  split at h <;> rename_i hvalid
  · have he : d.set! v.1 v.2.toUInt8=e := Option.some.inj h
    subst e
    refine ⟨by simp,?_,hvalid.2.1,hvalid.2.2.1,?_,hvalid.2.2.2⟩
    · rw [ByteArray.getElem!_set!_self _ _ _ hvalid.1]
      simp [Nat.mod_eq_of_lt (by omega : v.2<256)]
    · intro i hi
      exact ByteArray.getElem!_set!_ne _ _ _ _ (Ne.symm hi)
  · contradiction

theorem fill_sound {d e : ByteArray} {vs : List Entry}
    (h : fill d vs=some e)
    (hrange : ∀ i, i<d.size → d[i]!.toNat≤19) :
    e.size=d.size ∧
    (∀ i, i<e.size → e[i]!.toNat≤19) ∧
    (∀ i : Nat, d[i]!≠0 → e[i]! = d[i]!) ∧
    (∀ v∈vs, e[v.1]!.toNat=v.2) := by
  induction vs generalizing d e with
  | nil =>
    have he : d=e := Option.some.inj h
    subst e
    exact ⟨rfl,hrange,fun _ _ => rfl,by simp⟩
  | cons v vs ih =>
    simp only [fill] at h
    cases hw : writeOnce d v with
    | none => simp [hw] at h
    | some b =>
      have H := writeOnce_sound hw
      have hb : ∀ i, i<b.size → b[i]!.toNat≤19 := by
        intro i hi
        by_cases he : i=v.1
        · subst i; rw [H.2.1]; exact H.2.2.2.1
        · rw [H.2.2.2.2.1 i he];exact hrange i (H.1 ▸ hi)
      simp [hw] at h
      obtain ⟨hsize,hr,hkeep,hm⟩ := ih h hb
      refine ⟨hsize.trans H.1,hr,?_,?_⟩
      · intro i hne
        have hi : i≠v.1 := by intro h; subst i;exact hne H.2.2.2.2.2
        rw [hkeep i (by rw [H.2.2.2.2.1 i hi];exact hne),H.2.2.2.2.1 i hi]
      · intro w hmem
        rcases List.mem_cons.mp hmem with rfl|hm'
        · have hn : b[w.1]!≠0 := by
            intro hzero
            have H' := H.2.1
            rw [hzero] at H'
            simp at H'
            omega
          rw [hkeep _ hn,H.2.1]
        · exact hm _ hm'

def effectiveBytes (data : ByteArray) (id z : Nat) : Nat :=
  let r := data[id*208+z]!.toNat
  if r=0 then 19 else r

theorem grid_write_once_exact {p : RankPack} {d e : ByteArray} {vs : List Entry}
    (h : fill d vs=some e) (hsize : d.size=rowCount*208)
    (hrange : ∀ i, i<d.size → d[i]!.toNat≤19)
    (hbind : ∀ id z r, id<rowCount → z<208 → 0<r → r≤19 →
      atomIn ((packFirst p r)[id]?.getD []) z=true → (id*208+z,r)∈vs) :
    FirstGridExact p (effectiveBytes e) := by
  obtain ⟨hs,hr,_,hmem⟩ := fill_sound h hrange
  constructor
  · intro id z hid hz
    have hi : id*208+z<e.size := by rw [hs,hsize];omega
    dsimp only [effectiveBytes]
    split
    · decide
    · exact hr _ hi
  · intro id z r hid hz hr h19 ha
    have H := hmem _ (hbind id z r hid hz hr h19 ha)
    simp only [effectiveBytes,H,Nat.ne_of_gt hr,if_false]

theorem fill_append (d : ByteArray) (xs ys : List Entry) :
    fill d (xs++ys)=(fill d xs).bind (fun b => fill b ys) := by
  induction xs generalizing d with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.cons_append,fill]
    cases h : writeOnce d x <;> simp [ih]

def packAtomWrites (p : RankPack) : List Entry :=
  (List.range' 1 19).flatMap fun r =>
    (List.range rowCount).flatMap fun id =>
      ((packFirst p r)[id]?.getD []).flatMap fun (a,b) =>
        (List.range' a (b-a)).map fun z => (id*208+z,r)

theorem pack_atom_writes_mem {p : RankPack} {id z r : Nat}
    (hid : id<rowCount) (_hz : z<208) (hr : 0<r) (h19 : r≤19)
    (ha : atomIn ((packFirst p r)[id]?.getD []) z=true) :
    (id*208+z,r)∈packAtomWrites p := by
  apply List.mem_flatMap.mpr
  refine ⟨r,?_,?_⟩
  · apply List.mem_range'.mpr
    exact ⟨r-1,by omega,by omega⟩
  apply List.mem_flatMap.mpr
  refine ⟨id,List.mem_range.mpr hid,?_⟩
  obtain ⟨ab,hab,hzab⟩ := List.any_eq_true.mp ha
  have H := of_decide_eq_true hzab
  apply List.mem_flatMap.mpr
  refine ⟨ab,hab,?_⟩
  apply List.mem_map.mpr
  refine ⟨z,?_,rfl⟩
  apply List.mem_range'.mpr
  exact ⟨z-ab.1,by omega,by omega⟩

theorem pack_grid_write_once_exact {p : RankPack} {d e : ByteArray}
    (h : fill d (packAtomWrites p)=some e) (hsize : d.size=rowCount*208)
    (hrange : ∀ i, i<d.size → d[i]!.toNat≤19) :
    FirstGridExact p (effectiveBytes e) :=
  grid_write_once_exact h hsize hrange (fun _ _ _ => pack_atom_writes_mem)

theorem first_grid_exact_check {p : RankPack} {grid : RankGrid}
    (h : FirstGridExact p grid)
    (hbound : ∀ id r, id<rowCount → 0<r → r≤19 →
      ∀ ab∈((packFirst p r)[id]?.getD []), ab.2≤208) : firstGridCheck p grid=true := by
  unfold firstGridCheck
  apply List.all_eq_true.mpr
  intro id hid
  have hi := List.mem_range.mp hid
  refine Bool.and_eq_true_iff.mpr ⟨List.all_eq_true.mpr ?_,List.all_eq_true.mpr ?_⟩
  · intro z hz
    exact decide_eq_true (h.1 id z hi (List.mem_range.mp hz))
  · intro r hr
    obtain ⟨k,hk,he⟩ := List.mem_range'.mp hr
    have hr1 : 0<r := by omega
    have h19 : r≤19 := by omega
    apply List.all_eq_true.mpr
    intro ab hab
    apply List.all_eq_true.mpr
    intro z hz
    obtain ⟨j,hj,he'⟩ := List.mem_range'.mp hz
    have hzab : ab.1≤z ∧ z+1≤ab.2 := by omega
    have hz208 : z<208 := by have hb := hbound id r hi hr1 h19 ab hab;omega
    have ha : atomIn ((packFirst p r)[id]?.getD []) z=true := by
      exact List.any_eq_true.mpr ⟨ab,hab,decide_eq_true hzab⟩
    exact decide_eq_true (h.2 id z r hi hz208 hr1 h19 ha)

#print axioms first_grid_exact_check
#print axioms fill_sound
#print axioms grid_write_once_exact
#print axioms pack_grid_write_once_exact
end Berstein.HazelGridWriteOnce19
