import HazelBranchPackIO19
import HazelBranchCached19

/-! Streaming first-rank replay: the root target is exactly the
parsed newly earned bands of (rank,id), the supply table is the
ordinary table plus the cumulative lower-rank masks, and a donor
retains the rank-dependent length cap. All acceptance is through
the pure capped checker (or its proven equivalent geometry cache). -/
namespace Berstein.HazelRankBatchReplay19
open Berstein.HazelBranch19 Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveHazelPacket Berstein.AdaptiveBudCoverTree
open Berstein.HazelBranchPackIO19 (liftE readPackAt)

def strictlyIncreasing : List Nat → Bool
  | a::b::rest => a < b && strictlyIncreasing (b::rest)
  | _ => true

def parseIds (s : String) : Except String (List Nat) :=
  ((s.splitOn "\n").filter (· != "")).mapM parseNat

def readRow (file : IO.FS.Handle) (first : String) : IO (Array String × String) := do
  let mut lines := #[first]
  repeat
    let raw ← file.getLine
    if raw.isEmpty then return (lines,"")
    let line := raw.trimAsciiEnd.toString
    if line.startsWith "R " then return (lines,line)
    lines := lines.push line
  return (lines,"")

def checkedFirstRow (parts : Nat) (rows : Rows) (cuts : Array Rat)
    (p : RankPack) (level id : Nat) (lines : Array String) (cache : AxisCache)
    (cached : Bool) : Except String (Counts × AxisCache) := do
  unless id < rowCount && 1 ≤ level && level ≤ 19 do throw "rank identity"
  let row := canonicalRow rows id
  unless monitoredRow row do throw "rank row is not monitored"
  let target := canonicalNeed (packFirst p level) id
  unless !target.isEmpty do throw "empty first-band target"
  let ts := parseTokens lines[0]!
  unless ts.size = 2 && ts[0]! = "R" && (← parseNat ts[1]!) = id do
    throw "row identity"
  let (j,box,c,tree) ← readProof parts row cuts (lines.push "") 1 target {}
  let k : Int := (id%419:Int)-419
  unless box == ⟨0,parts,0,parts,k*64,(k+1)*64⟩ &&
    realBox parts row cuts box == canonicalBox row id && j = lines.size do
    throw "canonical root/trace mismatch"
  if cached then
    let (ok,cache') := cappedCachedTree row (packMasks p) level (canonicalBox row id) target tree cache
    unless ok do throw "capped cached rank checker rejected"
    pure ({c with rows := 1},cache')
  else
    unless check (cappedRankDonor row (packMasks p) level) (canonicalBox row id) target tree do
      throw "capped rank checker rejected"
    pure ({c with rows := 1},cache)

def addCounts (a b : Counts) : Counts :=
  ⟨a.rows+b.rows,a.boxes+b.boxes,a.donors+b.donors,a.leaves+b.leaves,a.splits+b.splits⟩

def replay (rows : Rows) (cuts : Array Rat) (p : RankPack) (level : Nat)
    (trace : IO.FS.Handle) (ids : List Nat) (cached : Bool) : IO Counts := do
  let mut first := (← trace.getLine).trimAsciiEnd.toString
  let mut totals : Counts := {}
  let mut cache : AxisCache := {}
  for id in ids do
    unless first == s!"R {id}" do throw (IO.userError s!"missing/duplicate/out-of-order row {id}")
    let (lines,next) ← readRow trace first
    match checkedFirstRow 16 rows cuts p level id lines cache cached with
    | .error err => throw (IO.userError s!"level {level}, id {id}: {err}")
    | .ok (n,c') =>
      totals := addCounts totals n
      cache := c'
    first := next
    if totals.rows % 1000 == 0 then
      IO.eprintln s!"rank {level}, checked prefix {totals.rows}, last id {id}"
  unless first.isEmpty do throw (IO.userError "extra trace row")
  pure totals


/-- One verified rank pack per process, a fresh geometry cache at
each explicit batch boundary. Every donor and root is still checked
using checkedFirstRow, and the selected ID order is enforced.
A complete run checks all supplied rows, not necessarily the full
rank; the full mode additionally checks exact partition equality. -/
def run (args : List String) : IO Unit := do
  let [r,c,first,manifest,l,mode] := args |
    throw (IO.userError "usage: rows chart first-rank.txt batch-manifest level selected|full")
  unless ["selected","full"].contains mode do throw (IO.userError "bad batch mode")
  let rows ← liftE (parseRows (← IO.FS.readFile r))
  let cuts ← liftE (readCutData (← IO.FS.readFile c))
  let level ← liftE (parseNat l)
  unless 1≤level && level≤19 do throw (IO.userError "rank outside 1..19")
  let mut batches : List (String × String × List Nat) := []
  let mut prior : Option Nat := none
  for line in (← IO.FS.readFile manifest).splitOn "\n" do
    if line.isEmpty then continue
    let [idsPath,tracePath] := (line.splitOn " ").filter (· != "") |
      throw (IO.userError "batch manifest record")
    let ids ← liftE (parseIds (← IO.FS.readFile idsPath))
    unless !ids.isEmpty && strictlyIncreasing ids do throw (IO.userError "bad batch ids")
    if let some x := prior then
      unless x < ids.head! do throw (IO.userError "duplicate or out-of-order batch")
    prior := ids.getLast?
    batches := (idsPath,tracePath,ids)::batches
  batches := batches.reverse
  unless !batches.isEmpty do throw (IO.userError "empty batch manifest")
  let (pack,records,counts) ← readPackAt first level
  IO.eprintln s!"pack parsed {records} records through rank {level}; atoms {counts.foldl (· + ·) 0}"
  if mode=="full" then
    unless rankIdPartitionCheck pack level (batches.map fun (_,_,ids) => ids) do
      throw (IO.userError "full rank partition incomplete")
  let mut totals : Counts := {}
  for (idsPath,tracePath,ids) in batches do
    let handle ← IO.FS.Handle.mk tracePath .read
    let res ← replay rows cuts pack level handle ids true
    totals := addCounts totals res
    -- Each line is emitted only after exact EOF and all requested rows.
    IO.println s!"BATCH {idsPath}: {repr res}"
    (← IO.getStdout).flush
  IO.println s!"rank {level} {mode}-batch-total: {repr totals}"

end Berstein.HazelRankBatchReplay19

def main := Berstein.HazelRankBatchReplay19.run
