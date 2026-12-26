import HazelBranchPartition19

/-! Reconstruct cumulative ranks from a streaming, sorted first-rank
partition; then run the pure checked implications in HazelBranchPartition19.
The input builder is untrusted and the finite tests check its output.
The coverage trees themselves are separate inputs. -/
namespace Berstein.HazelBranchPackIO19
open Berstein.HazelBranch19 Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveHazelPacket Berstein.AdaptiveBudCoverTree

def liftE {α} (x : Except String α) : IO α :=
  match x with
  | .ok x => pure x
  | .error e => throw (IO.userError e)

def parseFirstLine (line : String) : Except String (Nat × Nat × Runs) := do
  let t := parseTokens line
  unless t.size ≥ 4 && t.size % 2 = 0 do throw "wrong first-rank record length"
  let rank ← parseNat t[0]!
  let id ← parseNat t[1]!
  unless 1 ≤ rank && rank ≤ 19 && id < rowCount do throw "bad first-rank identity"
  let mut result : Runs := []
  for k in List.range ((t.size-2)/2) do
    let a ← parseNat t[2*k+2]!
    let b ← parseNat t[2*k+3]!
    unless a < b && b ≤ 208 do throw "bad first-rank band"
    if let q :: _ := result then
      unless q.2 < a do throw "unordered first-rank runs"
    result := (a,b) :: result
  pure (rank,id,result.reverse)

def mergeRuns (xs ys : Runs) : Runs :=
  (((xs ++ ys).mergeSort (fun a b => a.1 ≤ b.1)).foldl
    (fun acc p => match acc with
      | [] => [p]
      | q :: qs =>
        if p.1 ≤ q.2 then (q.1,max p.2 q.2) :: qs else p :: q :: qs) []).reverse

def countAtoms (r : Runs) := r.foldl (fun n p => n+p.2-p.1) 0

def flushLevel (p : RankPack) (gain : Rows) (ids : List Nat) : RankPack := Id.run do
  let mut current := if p.cumulative.size = 1 then Array.replicate rowCount []
    else p.cumulative.back!
  for id in ids do
    current := current.set! id (mergeRuns current[id]! gain[id]!)
  return ⟨p.cumulative.push current,p.first.push gain⟩

def readPack (path : String) : IO (RankPack × Nat × Array Nat) := do
  let f ← IO.FS.Handle.mk path .read
  let mut pack : RankPack := ⟨#[#[]],#[#[]]⟩
  let mut level := 1
  let mut previous : Option Nat := none
  let mut gain : Rows := Array.replicate rowCount []
  let mut ids : List Nat := []
  let mut nrecords := 0
  let mut counts := Array.replicate 20 0
  repeat
    let line ← f.getLine
    if line.isEmpty then break
    let (rank,id,runs) ← liftE (parseFirstLine line.trimAscii.toString)
    unless rank ≥ level do throw (IO.userError "rank records not sorted")
    while level < rank do
      pack := flushLevel pack gain ids
      IO.println s!"parsed rank {level}, earned atoms {counts[level]!}, rows {ids.length}"
      level := level+1
      gain := Array.replicate rowCount []
      previous := none
      ids := []
    if let some old := previous then
      unless old < id do throw (IO.userError "duplicate or unsorted row")
    gain := gain.set! id runs
    ids := id :: ids
    previous := some id
    counts := counts.modify rank (· + countAtoms runs)
    nrecords := nrecords+1
  while level ≤ 19 do
    pack := flushLevel pack gain ids
    IO.println s!"parsed rank {level}, earned atoms {counts[level]!}, rows {ids.length}"
    level := level+1
    gain := Array.replicate rowCount []
    ids := []
  pure (pack,nrecords,counts)

/-- For replaying a single rank, retain only the previous eight cumulative
masks (maximum donor charge is eight), and the exact first bands for the
selected rank. Earlier omitted masks are empty and could only reject a
transition, never manufacture support. The complete partition checker
uses every first-band record separately. -/
def readPackAt (path : String) (target : Nat) : IO (RankPack × Nat × Array Nat) := do
  let f ← IO.FS.Handle.mk path .read
  let mut level := 1
  let mut previous : Option Nat := none
  let mut gain : Rows := Array.replicate rowCount []
  let mut ids : List Nat := []
  let mut current : Rows := Array.replicate rowCount []
  let mut masks : RankArray := #[#[]]
  let mut first : RankArray := #[#[]]
  let mut counts := Array.replicate 20 0
  let mut nrecords := 0
  repeat
    let line ← f.getLine
    if line.isEmpty then break
    let (rank,id,runs) ← liftE (parseFirstLine line.trimAscii.toString)
    unless rank ≥ level do throw (IO.userError "rank records not sorted")
    while level < min rank (target+1) do
      for z in ids do
        current := current.set! z (mergeRuns current[z]! gain[z]!)
      masks := masks.push (if target ≤ level+8 then current else #[])
      first := first.push (if level=target then gain else #[])
      IO.println s!"parsed rank {level}, earned atoms {counts[level]!}, rows {ids.length}"
      level := level+1
      gain := Array.replicate rowCount []
      previous := none
      ids := []
    if rank > target then break
    if let some old := previous then
      unless old < id do throw (IO.userError "duplicate/unsorted row")
    gain := gain.set! id runs
    ids := id::ids
    previous := some id
    nrecords := nrecords+1
    counts := counts.modify rank (·+countAtoms runs)
  while level ≤ target do
    for z in ids do
      current := current.set! z (mergeRuns current[z]! gain[z]!)
    masks := masks.push (if target ≤ level+8 then current else #[])
    first := first.push (if level=target then gain else #[])
    IO.println s!"parsed rank {level}, earned atoms {counts[level]!}, rows {ids.length}"
    level := level+1
    gain := Array.replicate rowCount []
    ids := []
  pure (⟨masks,first⟩,nrecords,counts)

end Berstein.HazelBranchPackIO19
