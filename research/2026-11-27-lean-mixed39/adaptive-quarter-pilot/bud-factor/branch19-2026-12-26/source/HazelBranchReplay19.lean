import HazelBranchPackIO19
import HazelBranchCached19

/-! Streaming first-rank replay: the root target is exactly the
parsed newly earned bands of (rank,id), the supply table is the
ordinary table plus the cumulative lower-rank masks, and a donor
retains the rank-dependent length cap. All acceptance is through
the pure capped checker (or its proven equivalent geometry cache). -/
namespace Berstein.HazelBranchReplay19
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

def run (args : List String) : IO Unit := do
  let [r,c,first,trace,idPath,l,mode] := args |
    throw (IO.userError "usage: rows chart first-rank.txt trace ids level selected|selected-cached|full|full-cached|partition-only")
  let rows ← liftE (parseRows (← IO.FS.readFile r))
  let cuts ← liftE (readCutData (← IO.FS.readFile c))
  let level ← liftE (parseNat l)
  unless 1 ≤ level && level ≤ 19 do throw (IO.userError "rank outside 1..19")
  let (pack,records,counts) ← readPackAt first level
  IO.eprintln s!"pack parsed {records} records through rank {level}; atoms {counts.foldl (· + ·) 0}"
  let ids ← liftE (parseIds (← IO.FS.readFile idPath))
  unless !ids.isEmpty && strictlyIncreasing ids do throw (IO.userError "bad ids")
  if mode == "partition-only" then
    unless rankIdPartitionCheck pack level [ids] do throw (IO.userError "rank partition incomplete")
    IO.println s!"rank {level}: partition-only {ids.length} ids; no trees checked"
    return
  unless ["selected","selected-cached","full","full-cached"].contains mode do
    throw (IO.userError "bad mode")
  if mode == "full" || mode == "full-cached" then
    unless rankIdPartitionCheck pack level [ids] do throw (IO.userError "rank partition incomplete")
  let handle ← IO.FS.Handle.mk trace .read
  let res ← replay rows cuts pack level handle ids (mode == "selected-cached" || mode == "full-cached")
  IO.println s!"rank {level} {mode}: {repr res}"
end Berstein.HazelBranchReplay19

def main (args : List String) : IO Unit := Berstein.HazelBranchReplay19.run args
