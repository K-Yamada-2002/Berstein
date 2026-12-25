import HazelRankFirstReplay

/-! The pure parser/checker API for a first-rank row implies the
row acceptance proposition used by the exact partition theorem.
Actual IO receipts remain in the runtime trust boundary. -/
namespace Berstein.HazelRankFirstReplay
open Berstein.HazelRankPilot Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveHazelPacket Berstein.AdaptiveBudCoverTree

private theorem exc_bind_error {α β : Type} (e : String) (f : α → Except String β) :
    ((Except.error e : Except String α) >>= f) = Except.error e := rfl
private theorem exc_bind_ok {α β : Type} (x : α) (f : α → Except String β) :
    ((Except.ok x : Except String α) >>= f) = f x := rfl
private theorem exc_throw {α : Type} (e : String) :
    (throw e : Except String α) = Except.error e := rfl
private theorem exc_pure {α : Type} (x : α) : (pure x : Except String α) = Except.ok x := rfl
attribute [local simp] exc_bind_error exc_bind_ok exc_throw exc_pure

theorem checked_first_row_sound {parts : Nat} {rows : Rows} {cuts : Array Rat}
    {p : RankPack} {level id : Nat} {lines : Array String}
    {cache cache' : AxisCache} {cached : Bool} {counts : Counts}
    (h : checkedFirstRow parts rows cuts p level id lines cache cached = .ok (counts,cache')) :
    FirstRowAccepted p rows level id ∧ counts.rows = 1 := by
  by_cases hi : id<rowCount <;> by_cases hl : 1≤level <;> by_cases hu : level≤13
  all_goals simp [checkedFirstRow,hi,hl,hu] at h
  by_cases hm : monitoredRow (canonicalRow rows id) = true
  all_goals simp [hm] at h
  by_cases he : canonicalNeed (packFirst p level) id = []
  all_goals simp [he] at h
  cases hp : parseNat (parseTokens lines[0]!)[1]! with
  | error e => simp [hp] at h
  | ok x =>
    simp [hp] at h
    split at h
    · cases ht : readProof parts (canonicalRow rows id) cuts (lines.push "") 1
          (canonicalNeed (packFirst p level) id) {} with
      | error e => simp [ht] at h
      | ok data =>
        obtain ⟨j,box,c,tree⟩ := data
        simp [ht] at h
        split at h
        · cases cached
          · simp at h
            split at h
            · rename_i hc
              refine ⟨⟨tree,hc⟩,?_⟩
              exact (congrArg (fun p : Counts × AxisCache => p.1.rows) (Except.ok.inj h)).symm
            · contradiction
          · simp at h
            split at h
            · rename_i hc
              refine ⟨⟨tree,?_⟩,?_⟩
              · exact (cappedCachedTree_eq _ _ _ _ _ _ _).symm.trans hc
              · exact (congrArg (fun p : Counts × AxisCache => p.1.rows) (Except.ok.inj h)).symm
            · contradiction
        · contradiction
    · contradiction

theorem checked_first_partitions_to_all {p : RankPack} {rows : Rows} {cuts : Array Rat}
    (batches : Nat → List (List Nat))
    (hp : ∀ level, 0<level → level≤13 → rankIdPartitionCheck p level (batches level) = true)
    (ha : ∀ level, 0<level → level≤13 →
      ∀ ids ∈ batches level, ∀ id ∈ ids,
        ∃ (parts : Nat) (lines : Array String) (cache cache' : AxisCache) (cached : Bool) (counts : Counts),
          checkedFirstRow parts rows cuts p level id lines cache cached = .ok (counts,cache')) :
    AllFirstTrees p rows := by
  apply all_first_from_partitions batches hp
  intro level hl hu ids hids id hid
  obtain ⟨parts,lines,cache,cache',cached,counts,H⟩ := ha level hl hu ids hids id hid
  exact (checked_first_row_sound H).1

#print axioms checked_first_row_sound
#print axioms checked_first_partitions_to_all
end Berstein.HazelRankFirstReplay
