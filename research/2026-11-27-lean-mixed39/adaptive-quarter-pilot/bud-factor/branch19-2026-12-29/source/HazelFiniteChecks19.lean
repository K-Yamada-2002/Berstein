import HazelCertificateBinding19

/-! Pure finite Boolean wrappers for the certificate interfaces.
The large IO replays can justify these predicates by matching the
exact indexed checks. Defining the wrappers is not itself evidence
that they have been executed or that all required certificates exist. -/
namespace Berstein.HazelFiniteChecks19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.AdaptiveWidthGeometry
open Berstein.HazelBranch19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.HazelProtectRecursive19 Berstein.HazelHybridSafe19 Berstein.HazelHybridLong19
open Berstein.HazelBankJoint19 Berstein.HazelLocalSchedule19
open Berstein.HazelLocalSelector19 Berstein.HazelFullWitness19
open Berstein.HazelGridSpec19 Berstein.HazelBranchCertified19
open Berstein.HazelChosenCutJoin19 Berstein.HazelResidualCensusSound19
open Berstein.HazelCutSafety19 Berstein.HazelFlagCensus19
open Berstein.HazelCertificateBinding19

set_option maxRecDepth 50000
set_option maxHeartbeats 8000000

abbrev TreeLookup := Nat → Nat → Option (CoverTree TraceDonor)

def normalFirstCheck (rows : Rows) (p : RankPack) (flags : Flags)
    (bank : Bank) (trees : TreeLookup) : Bool :=
  (List.range 20).all fun r =>
    if r=0 then true else
      (List.range rowCount).all fun id =>
        let row := canonicalRow rows id
        let need := (packFirst p r)[id]?.getD []
        if monitoredRow row && !need.isEmpty then
          match trees r id with
          | none => false
          | some tree => check (longHybridDonor flags bank row (packMasks p) r)
              (canonicalBox row id) (toBands need) tree
        else true

theorem normal_first_check_sound {rows : Rows} {p : RankPack} {flags : Flags}
    {bank : Bank} {trees : TreeLookup}
    (hc : normalFirstCheck rows p flags bank trees=true) :
    NormalFirstCertificates rows p flags bank := by
  intro id r z hid hr h19 hz hmon hatom
  have H := List.all_eq_true.mp hc r (List.mem_range.mpr (by omega))
  simp only [show r≠0 by omega,if_false] at H
  have H' := List.all_eq_true.mp H id (List.mem_range.mpr hid)
  have hne : ((packFirst p r)[id]?.getD []).isEmpty=false := by
    cases he : (packFirst p r)[id]?.getD [] with
    | nil => simp [he,atomIn] at hatom
    | cons a as => rfl
  simp only [hmon,hne,Bool.not_false,Bool.and_self,if_true] at H'
  cases ht : trees r id with
  | none => simp [ht] at H'
  | some tree => exact ⟨tree,by simpa [ht] using H'⟩

def normalOrdinaryCheck (rows : Rows) (p : RankPack) (flags : Flags)
    (bank : Bank) (trees : TreeLookup) : Bool :=
  (List.range rowCount).all fun id =>
    let row := canonicalRow rows id
    if !monitoredRow row && !(rows[id]?.getD []).isEmpty then
      match trees 19 id with
      | none => false
      | some tree => check (longHybridDonor flags bank row (packMasks p) 19)
          (canonicalBox row id) (canonicalNeed rows id) tree
    else true

theorem normal_ordinary_check_sound {rows : Rows} {p : RankPack} {flags : Flags}
    {bank : Bank} {trees : TreeLookup}
    (hc : normalOrdinaryCheck rows p flags bank trees=true) :
    NormalOrdinaryCertificates rows p flags bank := by
  intro id z hid hz hmon hatom
  have H := List.all_eq_true.mp hc id (List.mem_range.mpr hid)
  have hne : (rows[id]?.getD []).isEmpty=false := by
    cases he : rows[id]?.getD [] with
    | nil => simp [he,atomIn] at hatom
    | cons a as => rfl
  simp only [hmon,hne,Bool.not_false,Bool.and_self,if_true] at H
  cases ht : trees 19 id with
  | none => simp [ht] at H
  | some tree => exact ⟨tree,by simpa [ht] using H⟩

/-- This is the same row complement test used by the residual replay:
nonmonitored rows need only an empty residual, never a fictitious
complement on a row not ranked by the monitor. -/
def residualRowsCheck (p : RankPack) (rows : Rows)
    (missing : Nat → Nat → Runs) : Bool :=
  (List.range 15).all fun j =>
    let r := j+5
    (List.range rowCount).all fun id =>
      if monitoredRow (canonicalRow rows id) then
        stepRowCheck ((packMasks p r)[id]?.getD []) (rows[id]?.getD []) (missing r id)
      else (missing r id).isEmpty

theorem residual_rows_check_sound {p : RankPack} {rows : Rows}
    {missing : Nat → Nat → Runs}
    (hc : residualRowsCheck p rows missing=true) : ResidualRows p rows missing := by
  intro r id h5 h19 hid hmon
  have H := List.all_eq_true.mp hc (r-5) (List.mem_range.mpr (by omega))
  have H' := List.all_eq_true.mp H id (List.mem_range.mpr hid)
  simpa only [show r-5+5=r by omega,hmon,if_true] using H'

/-- Unoptimized direct enumeration of every relevant residual atom.
For large inputs the grouped inverse enumeration is preferable, but
it must cover exactly these same cases. -/
def residualCensusCheck (bounds : WidthBounds) (flags : Flags)
    (missing : Nat → Nat → Runs) : Bool :=
  cutCandidates.all fun c =>
    (List.range 42).all fun other =>
      [false,true].all fun side =>
        [false,true].all fun flip =>
          (List.range 419).all fun b =>
            let k : Int := (b:Int)-419
            (missing c.rankTest (censusId c other side flip k)).all fun (a,b) =>
              (List.range' a (b-a)).all fun z =>
                checkCandidate bounds flags c other side flip k z

theorem residual_census_check_sound {bounds : WidthBounds} {flags : Flags}
    {missing : Nat → Nat → Runs}
    (hc : residualCensusCheck bounds flags missing=true) :
    ResidualComplete bounds flags missing := by
  intro c hmem other side flip k z ho hk hk' hz ha
  have H := List.all_eq_true.mp hc c hmem
  have H := List.all_eq_true.mp H other (List.mem_range.mpr ho)
  have H := List.all_eq_true.mp H side (by cases side <;> simp)
  have H := List.all_eq_true.mp H flip (by cases flip <;> simp)
  let b := (k+419).toNat
  have hb : b<419 := by dsimp [b]; omega
  have H := List.all_eq_true.mp H b (List.mem_range.mpr hb)
  have hbin : (b:Int)-419=k := by dsimp [b]; omega
  simp only [hbin] at H
  obtain ⟨ab,hab,hzab⟩ := List.any_eq_true.mp ha
  have H := List.all_eq_true.mp H ab hab
  have hzab := of_decide_eq_true hzab
  have hzmem : z∈List.range' ab.1 (ab.2-ab.1) := by
    apply List.mem_range'.2
    exact ⟨z-ab.1,by omega,by omega⟩
  exact List.all_eq_true.mp H z hzmem

abbrev JobTreeLookup := JobKey → Option (CoverTree TraceDonor)

def decodeDuties (ds : List (Bool × List Nat)) : List Duty :=
  ds.map fun (side,word) => ⟨side,word⟩

theorem decode_job_duties (ps : List Duty) :
    decodeDuties (ps.map fun p => (p.side,p.word))=ps := by
  induction ps with
  | nil => rfl
  | cons p ps ih =>
    cases p
    simp [decodeDuties] at ih ⊢
    exact ih

def acceptedJobs (jobs : List JobKey) : JobKey → Bool :=
  fun key => jobs.contains key

def recursiveJobCheck (rows : Rows) (flags : Flags) (grid : RankGrid)
    (jobs : List JobKey) (trees : JobTreeLookup) (key : JobKey) : Bool :=
  let id := key.1
  let z := key.2.1
  let rank := key.2.2.1
  let ps := decodeDuties key.2.2.2
  let row := canonicalRow rows id
  let remaining := prune row rank ps
  decide (id<rowCount ∧ z<208 ∧ 0<rank ∧ rank≤19) &&
  ps.all (fun d => !d.word.isEmpty) &&
  (if remaining.isEmpty then true else
    match trees key with
    | none => false
    | some tree => check
        (checkLongRecursive 16 grid (acceptedJobs jobs) flags row rank remaining)
        (canonicalBox row id) [((z:Rat)/208,((z+1:Nat):Rat)/208)] tree)

def recursiveJobsCheck (rows : Rows) (flags : Flags) (grid : RankGrid)
    (jobs : List JobKey) (trees : JobTreeLookup) : Bool :=
  jobs.all (recursiveJobCheck rows flags grid jobs trees)

theorem recursive_jobs_check_sound {rows : Rows} {flags : Flags} {grid : RankGrid}
    {jobs : List JobKey} {trees : JobTreeLookup}
    (hc : recursiveJobsCheck rows flags grid jobs trees=true) :
    JobNonempty (acceptedJobs jobs) ∧ RecursiveCertificates rows flags grid (acceptedJobs jobs) := by
  constructor
  · intro id z rank ps hjob d hd
    have hmem : jobKey id z rank ps∈jobs := by simpa [acceptedJobs] using hjob
    have H := List.all_eq_true.mp hc _ hmem
    simp only [recursiveJobCheck,jobKey,decode_job_duties,Bool.and_eq_true] at H
    have hword := List.all_eq_true.mp H.1.2 d hd
    intro he
    simp [he] at hword
  · intro id z rank ps hid hz hr h19 hjob hpr
    have hmem : jobKey id z rank ps∈jobs := by simpa [acceptedJobs] using hjob
    have H := List.all_eq_true.mp hc _ hmem
    simp only [recursiveJobCheck,jobKey,decode_job_duties,Bool.and_eq_true] at H
    have hne : (prune (canonicalRow rows id) rank ps).isEmpty=false := by
      cases he : prune (canonicalRow rows id) rank ps
      · exact False.elim (hpr he)
      · rfl
    have H' := H.2
    simp only [hne,Bool.false_eq_true,if_false] at H'
    cases ht : trees (id,z,rank,ps.map fun p => (p.side,p.word)) with
    | none => simp [ht] at H'
    | some tree => exact ⟨tree,by simpa [ht] using H'⟩

/-- Every bank entry is a checked accepted job at the selected
effective rank, and all entries at a common (id,atom) have identical
duty lists. The parser's uniqueness guarantee is no longer assumed. -/
def bankCheck (bank : Bank) (grid : RankGrid) (jobs : List JobKey) : Bool :=
  (List.range bank.size).all fun id =>
    let entries := (bank[id]?.getD [])
    entries.all fun (z,ps) =>
      ps.all (fun d => !d.word.isEmpty) &&
      acceptedJobs jobs (jobKey id z (effective grid id z) ps) &&
      entries.all (fun (z',qs) => if z=z' then decide (ps=qs) else true)

theorem bank_entry_id_lt {bank : Bank} {id z : Nat} {ps : List Duty}
    (h : (z,ps)∈(bank[id]?.getD [])) : id<bank.size := by
  by_contra hn
  have he : bank[id]?=none := Array.getElem?_eq_none (by omega)
  simp [he] at h

theorem bank_check_sound {bank : Bank} {grid : RankGrid} {jobs : List JobKey}
    (hc : bankCheck bank grid jobs=true) :
    UniqueBank bank ∧ BankReady bank grid (acceptedJobs jobs) := by
  constructor
  · intro id z ps qs hp hq
    have H := List.all_eq_true.mp hc id (List.mem_range.mpr (bank_entry_id_lt hp))
    have H' := List.all_eq_true.mp H (z,ps) hp
    have H'' := List.all_eq_true.mp (Bool.and_eq_true_iff.mp H').2 (z,qs) hq
    simpa using H''
  · intro id z ps hp
    have H := List.all_eq_true.mp hc id (List.mem_range.mpr (bank_entry_id_lt hp))
    have H' := List.all_eq_true.mp H (z,ps) hp
    have H'' := Bool.and_eq_true_iff.mp (Bool.and_eq_true_iff.mp H').1
    refine ⟨?_,H''.2⟩
    intro d hd he
    have Hd := List.all_eq_true.mp H''.1 d hd
    simp [he] at Hd

/-- Validate each actual first-band atom rather than every
rank/atom pair. The separate grid bound covers all row atoms. -/
def firstGridCheck (p : RankPack) (grid : RankGrid) : Bool :=
  (List.range rowCount).all fun id =>
    (List.range 208).all (fun z => decide (grid id z≤19)) &&
    (List.range' 1 19).all fun r =>
      ((packFirst p r)[id]?.getD []).all fun (a,b) =>
        (List.range' a (b-a)).all fun z => decide (grid id z=r)

theorem first_grid_check_sound {p : RankPack} {grid : RankGrid}
    (hc : firstGridCheck p grid=true) : FirstGridExact p grid := by
  constructor
  · intro id z hid hz
    have H := List.all_eq_true.mp hc id (List.mem_range.mpr hid)
    exact of_decide_eq_true
      (List.all_eq_true.mp (Bool.and_eq_true_iff.mp H).1 z (List.mem_range.mpr hz))
  · intro id z r hid hz hr h19 ha
    have H := List.all_eq_true.mp hc id (List.mem_range.mpr hid)
    have hrange : r∈List.range' 1 19 := by
      apply List.mem_range'.2
      exact ⟨r-1,by omega,by omega⟩
    have H' := List.all_eq_true.mp (Bool.and_eq_true_iff.mp H).2 r hrange
    obtain ⟨ab,hab,hzab⟩ := List.any_eq_true.mp ha
    have H'' := List.all_eq_true.mp H' ab hab
    have hzab := of_decide_eq_true hzab
    have hzmem : z∈List.range' ab.1 (ab.2-ab.1) := by
      apply List.mem_range'.2
      exact ⟨z-ab.1,by omega,by omega⟩
    exact of_decide_eq_true (List.all_eq_true.mp H'' z hzmem)

#print axioms bank_check_sound
#print axioms first_grid_check_sound
#print axioms normal_first_check_sound
#print axioms normal_ordinary_check_sound
#print axioms residual_rows_check_sound
#print axioms residual_census_check_sound
#print axioms recursive_jobs_check_sound
end Berstein.HazelFiniteChecks19
