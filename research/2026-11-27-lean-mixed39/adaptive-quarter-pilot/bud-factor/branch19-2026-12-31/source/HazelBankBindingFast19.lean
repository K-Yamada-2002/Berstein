import HazelFiniteChecks19
import Std.Data.HashSet.Lemmas

/-! Join the exact accepted recursive job identities to the final unique
whole-atom bank, without re-reading or recomputing every recursive tree.
The rank component is already checked on every header by the recursive
replayer. The theorem requires that same grid identity. -/
namespace Berstein.HazelBankBindingFast19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelProtectOne19 Berstein.HazelDuties35
open Berstein.HazelProtectRecursive19 Berstein.HazelHybridSafe19
open Berstein.HazelFiniteChecks19 Berstein.HazelLocalSelector19
set_option maxRecDepth 50000
set_option maxHeartbeats 3000000

abbrev RootKey := Nat × Nat × List (Bool × List Nat)

def projectRoot (key : JobKey) : RootKey := (key.1,key.2.1,key.2.2.2)

def bankRootCheck (bank : Bank) (jobs : List JobKey) : Bool :=
  let keys : Std.HashSet RootKey := Std.HashSet.ofList (jobs.map projectRoot)
  (List.range bank.size).all fun id =>
    let entries := (bank[id]?.getD [])
    entries.all fun (z,ps) =>
      ps.all (fun d => !d.word.isEmpty) &&
      keys.contains (projectRoot (jobKey id z 0 ps)) &&
      entries.all (fun (z',qs) => if z=z' then decide (ps=qs) else true)

theorem bank_root_check_sound {bank : Bank} {grid : RankGrid} {jobs : List JobKey}
    (hgrid : ∀ key∈jobs, key.2.2.1=effective grid key.1 key.2.1)
    (hc : bankRootCheck bank jobs=true) : bankCheck bank grid jobs=true := by
  unfold bankRootCheck at hc
  dsimp only at hc
  unfold bankCheck
  apply List.all_eq_true.mpr
  intro id hid
  have H := List.all_eq_true.mp hc id hid
  apply List.all_eq_true.mpr
  intro item hi
  obtain ⟨z,ps⟩ := item
  have H' := List.all_eq_true.mp H (z,ps) hi
  obtain ⟨⟨hne,hroot⟩,hunique⟩ := (Bool.and_eq_true_iff.mp H').imp_left Bool.and_eq_true_iff.mp
  rw [Std.HashSet.contains_ofList] at hroot
  have hm := List.contains_iff_mem.mp hroot
  obtain ⟨key,hkey,he⟩ := List.mem_map.mp hm
  rcases key with ⟨i,w,r,ds⟩
  simp only [projectRoot,jobKey,Prod.mk.injEq] at he
  obtain ⟨rfl,rfl,rfl⟩ := he
  have hr := hgrid (i,w,r,ps.map fun p => (p.side,p.word)) hkey
  have hk : jobKey i w (effective grid i w) ps∈jobs := by
    simpa only [jobKey,← hr] using hkey
  exact Bool.and_eq_true_iff.mpr ⟨Bool.and_eq_true_iff.mpr
    ⟨hne,by simpa [acceptedJobs] using hk⟩,hunique⟩

#print axioms bank_root_check_sound
end Berstein.HazelBankBindingFast19
