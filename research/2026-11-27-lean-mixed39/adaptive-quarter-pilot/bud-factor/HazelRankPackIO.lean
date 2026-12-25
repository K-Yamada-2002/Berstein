import HazelRankPartition

/-! Reconstruct cumulative ranks from a streaming, sorted first-rank
partition; then run the pure checked implications in HazelRankPartition.
The input builder is untrusted and the finite tests check its output.
The coverage trees themselves are separate inputs. -/
namespace Berstein.HazelRankPackIO
open Berstein.HazelRankPilot Berstein.AdaptiveHazelTraceCheck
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
  unless 1 ≤ rank && rank ≤ 13 && id < rowCount do throw "bad first-rank identity"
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
  let mut counts := Array.replicate 14 0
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
  while level ≤ 13 do
    pack := flushLevel pack gain ids
    IO.println s!"parsed rank {level}, earned atoms {counts[level]!}, rows {ids.length}"
    level := level+1
    gain := Array.replicate rowCount []
    ids := []
  pure (pack,nrecords,counts)

end Berstein.HazelRankPackIO
