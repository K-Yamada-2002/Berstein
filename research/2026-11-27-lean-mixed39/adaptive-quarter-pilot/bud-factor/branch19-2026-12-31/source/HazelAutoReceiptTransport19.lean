import HazelAutoDischargeAssembly19
import HazelLongRecursiveCached19
import Std.Data.HashSet.Lemmas

/-! Supply the exact pure recursive premise from a successful streamed
native receipt. The native checker uses the HashSet of previously
accepted job headers plus the checked direct-discharge function.
The full batch uses their final list. No success counter stands in for
a checked tree or the identity/whole-box tests. -/
namespace Berstein.HazelAutoReceiptTransport19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelProtectOne19 Berstein.HazelDuties35
open Berstein.HazelProtectRecursive19 Berstein.HazelFiniteChecks19
open Berstein.HazelReceiptTransport19 Berstein.HazelRecursiveMerge19
open Berstein.HazelAutoDischargeAssembly19
set_option maxRecDepth 50000
set_option maxHeartbeats 4000000

def streamAccepted (rows : Rows) (grid : RankGrid) (ks : Std.HashSet JobKey)
    (key : JobKey) : Bool := ks.contains key || directJob rows grid key

theorem direct_job_eq_native (rows : Rows) (grid : RankGrid) (key : JobKey) :
    directJob rows grid key =
      (let (i,z,r,ps) := key
       i<rowCount && z<208 && r=grid i z && 0<r &&
       (prune (canonicalRow rows i) r (ps.map (fun (side,w) => ⟨side,w⟩))).isEmpty) := by
  rcases key with ⟨i,z,r,ps⟩
  by_cases h1 : i<rowCount <;> by_cases h2 : z<208 <;>
    by_cases h3 : r=grid i z <;> by_cases h4 : 0<r <;>
    simp [directJob,decodeDuties,h1,h2,h3,h4]

theorem stream_accepted_eq (rows : Rows) (grid : RankGrid) (prior : List JobKey) :
    streamAccepted rows grid (Std.HashSet.ofList prior)=autoAccepted rows grid prior := by
  funext key
  simp [streamAccepted,autoAccepted,acceptedJobs,Std.HashSet.contains_ofList]

theorem long_donor_limit_mono {a b : Nat} (hab : a≤b)
    {row : RowData} {box : Box} {don : Donated TraceDonor}
    (hc : checkDonorLong a row box don=true) : checkDonorLong b row box don=true := by
  simp only [checkDonorLong,Bool.and_eq_true,decide_eq_true_eq] at hc ⊢
  have hlen : don.certificate.left.length+don.certificate.right.length≤b := by omega
  tauto

theorem long_recursive_limit_mono {a b : Nat} (hab : a≤b)
    {grid : RankGrid} {accepted : JobKey → Bool} {flags : Flags}
    {row : RowData} {rank : Nat} {ps : List Duty} {box : Box} {don : Donated TraceDonor}
    (hc : checkLongRecursive a grid accepted flags row rank ps box don=true) :
    checkLongRecursive b grid accepted flags row rank ps box don=true := by
  simp only [checkLongRecursive,checkRecursive,Bool.and_eq_true] at hc ⊢
  exact ⟨⟨⟨long_donor_limit_mono hab hc.1.1.1,hc.1.1.2⟩,hc.1.2⟩,hc.2⟩

theorem cached_prefix_long_transport {rows : Rows} {flags : Flags} {grid : RankGrid}
    {prior final : List JobKey}
    (hs : ∀ k∈prior, k∈final)
    {limit : Nat} (hl : limit≤16)
    {row : RowData} {rank : Nat} {ps : List Duty} {box : Box}
    {need : List Band} {tree : CoverTree TraceDonor} {cache : AxisCache}
    (hc : (cachedLongRecTree limit grid
      (streamAccepted rows grid (Std.HashSet.ofList prior))
      flags row rank ps box need tree cache).1=true) :
    check (checkLongRecursive 16 grid (autoAccepted rows grid final) flags row rank ps)
      box need tree=true := by
  rw [cachedLongRecTree_eq,stream_accepted_eq] at hc
  exact check_mono (fun _ _ h => long_recursive_limit_mono hl (recursive_donor_mono (auto_accept_mono hs) h)) hc

theorem cached_prefix_short_transport {rows : Rows} {flags : Flags} {grid : RankGrid}
    {prior final : List JobKey}
    (hs : ∀ k∈prior, k∈final)
    {row : RowData} {rank : Nat} {ps : List Duty} {box : Box}
    {need : List Band} {tree : CoverTree TraceDonor} {cache : AxisCache}
    (hc : (cachedRecTree grid
      (streamAccepted rows grid (Std.HashSet.ofList prior))
      flags row rank ps box need tree cache).1=true) :
    check (checkLongRecursive 16 grid (autoAccepted rows grid final) flags row rank ps)
      box need tree=true := by
  have H := cached_recursive_receipt_long hc
  rw [stream_accepted_eq] at H
  exact check_mono (fun _ _ h => recursive_donor_mono (auto_accept_mono hs) h) H

theorem auto_entry_of_tree {rows : Rows} {flags : Flags} {grid : RankGrid}
    {jobs : List JobKey} {trees : JobTreeLookup} {id z rank : Nat} {ps : List Duty}
    (hid : id<rowCount ∧ z<208 ∧ 0<rank ∧ rank≤19)
    (hwords : ps.all (fun d => !d.word.isEmpty)=true)
    {tree : CoverTree TraceDonor}
    (ht : trees (jobKey id z rank ps)=some tree)
    (hc : check (checkLongRecursive 16 grid (autoAccepted rows grid jobs) flags
        (canonicalRow rows id) rank (prune (canonicalRow rows id) rank ps))
      (canonicalBox (canonicalRow rows id) id)
      [((z:Rat)/208,((z+1:Nat):Rat)/208)] tree=true) :
    recursiveAutoEntryCheck rows flags grid jobs trees (jobKey id z rank ps)=true := by
  simp only [recursiveAutoEntryCheck,jobKey,decode_job_duties, Bool.and_eq_true,
    decide_eq_true_eq]
  refine ⟨⟨hid,hwords⟩,?_⟩
  split
  · rfl
  · rw [show trees (id,z,rank,ps.map (fun p => (p.side,p.word)))=some tree from ht]
    exact hc

theorem auto_entry_of_discharge {rows : Rows} {flags : Flags} {grid : RankGrid}
    {jobs : List JobKey} {trees : JobTreeLookup} {id z rank : Nat} {ps : List Duty}
    (hid : id<rowCount ∧ z<208 ∧ 0<rank ∧ rank≤19)
    (hwords : ps.all (fun d => !d.word.isEmpty)=true)
    (hd : prune (canonicalRow rows id) rank ps=[]) :
    recursiveAutoEntryCheck rows flags grid jobs trees (jobKey id z rank ps)=true := by
  simp [recursiveAutoEntryCheck,jobKey,decode_job_duties,hid,hwords,hd]

#print axioms direct_job_eq_native
#print axioms cached_prefix_long_transport
#print axioms cached_prefix_short_transport
#print axioms auto_entry_of_tree
#print axioms auto_entry_of_discharge
end Berstein.HazelAutoReceiptTransport19
