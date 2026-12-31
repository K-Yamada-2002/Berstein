import HazelLiveNeed19
import HazelBranchPackIO19
import HazelHybridLong19

/-! Streaming first-rank replay: the root target is exactly the
parsed newly earned bands of (rank,id), the supply table is the
ordinary table plus the cumulative lower-rank masks, and a donor
retains the rank-dependent length cap. All acceptance is through
the pure capped checker (or its proven equivalent geometry cache). -/
namespace Berstein.HazelLiveRowReplay19
open Berstein.HazelBranch19 Berstein.AdaptiveHazelTraceCheck
open Berstein.HazelHybridSafe19 Berstein.HazelHybridLong19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.AdaptiveHazelPacket Berstein.AdaptiveBudCoverTree
open Berstein.HazelBranchPackIO19 (liftE readPackAt)
open Berstein.HazelLiveNeed19

def readFlags (path : String) : IO Flags := do
  let f ← IO.FS.Handle.mk path .read
  let hdr ← f.getLine
  let ns ← liftE (((hdr.trimAscii.toString.splitOn " ").filter (· != "")).mapM parseNat)
  unless ns.toArray==masks do throw (IO.userError "flag mask")
  let mut flags : Flags := Array.replicate rowCount []
  let mut n := 0
  repeat
    let raw ← f.getLine
    if raw.isEmpty then break
    let [id,z,side,s,origin,w] := (raw.trimAscii.toString.splitOn " ").filter (· != "") |
      throw (IO.userError "flag record")
    let id ← liftE (parseNat id)
    let z ← liftE (parseNat z)
    let side ← liftE (parseNat side)
    let s ← liftE (parseNat s)
    let origin ← liftE (parseNat origin)
    unless id<rowCount && z<208 && side≤1 && s≤6 do throw (IO.userError "bad flag")
    let w := if w="-" then [] else w.toList.map (fun c => c.toNat-'0'.toNat)
    unless w.all (fun d => 1≤d && d≤3) do throw (IO.userError "flag digits")
    let flag : Flag := ⟨z,side=1,s,origin,w⟩
    unless !(flags[id]!.contains flag) do throw (IO.userError "duplicate flag")
    flags := flags.modify id (fun fs => flag::fs)
    n := n+1
  unless n=106158 do throw (IO.userError "expected all 106158 flags")
  pure flags

def readBank (path : String) : IO Bank := do
  let mut bank : Bank := Array.replicate rowCount []
  let f ← IO.FS.Handle.mk path .read
  let mut count := 0
  repeat
    let l ← f.getLine
    if l.isEmpty then break
    let t := parseTokens l.trimAscii.toString
    unless t.size≥5 do throw (IO.userError "bank record")
    let id ← liftE (parseNat t[0]!)
    let z ← liftE (parseNat t[1]!)
    let n ← liftE (parseNat t[2]!)
    unless id<rowCount && z<208 && 0<n && t.size=3+2*n &&
      !(bank[id]!.any fun e => e.1=z) do throw (IO.userError "invalid bank identity")
    let mut ps : List Duty := []
    for k in [:n] do
      let side ← liftE (parseNat t[3+2*k]!)
      let w := t[4+2*k]!.toList.map (fun c => c.toNat-'0'.toNat)
      unless side≤1 && !w.isEmpty && w.all (fun d => 1≤d && d≤3) do
        throw (IO.userError "bank duty")
      ps := ⟨side=1,w⟩ :: ps
    bank := bank.modify id (fun es => (z,ps.reverse)::es)
    count := count+1
  unless count=4487 do throw (IO.userError "bank root count")
  pure bank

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

def checkedFirstRow (parts : Nat) (flags : Flags) (bank : Bank) (rows : Rows) (cuts : Array Rat)
    (p : RankPack) (level id : Nat) (lines : Array String) (cache : AxisCache)
    (_cached : Bool) : Except String (Counts × AxisCache) := do
  unless id < rowCount && 1 ≤ level && level ≤ 19 do throw "rank identity"
  let row := canonicalRow rows id
  unless monitoredRow row do throw "rank row is not monitored"
  let target := liveNeed flags id ((packFirst p level)[id]?.getD [])
  unless !target.isEmpty do throw "empty first-band target"
  let ts := parseTokens lines[0]!
  unless ts.size = 2 && ts[0]! = "R" && (← parseNat ts[1]!) = id do
    throw "row identity"
  let (j,box,c,tree) ← readProof parts row cuts (lines.push "") 1 target {}
  let k : Int := (id%419:Int)-419
  unless box == ⟨0,parts,0,parts,k*64,(k+1)*64⟩ &&
    realBox parts row cuts box == canonicalBox row id && j = lines.size do
    throw "canonical root/trace mismatch"
  unless check (longHybridDonor flags bank row (packMasks p) level) (canonicalBox row id) target tree do
    throw "hybrid rank checker rejected"
  pure ({c with rows := 1},cache)

def addCounts (a b : Counts) : Counts :=
  ⟨a.rows+b.rows,a.boxes+b.boxes,a.donors+b.donors,a.leaves+b.leaves,a.splits+b.splits⟩

def replay (parts : Nat) (flags : Flags) (bank : Bank) (rows : Rows) (cuts : Array Rat) (p : RankPack) (level : Nat)
    (trace : IO.FS.Handle) (ids : List Nat) (cached : Bool) : IO Counts := do
  let mut first := (← trace.getLine).trimAsciiEnd.toString
  let mut totals : Counts := {}
  let mut cache : AxisCache := {}
  for id in ids do
    unless first == s!"R {id}" do throw (IO.userError s!"missing/duplicate/out-of-order row {id}")
    let (lines,next) ← readRow trace first
    match checkedFirstRow parts flags bank rows cuts p level id lines cache cached with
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
  let [r,c,first,flagPath,bankPath,trace,idPath,l,partsText,mode] := args |
    throw (IO.userError "usage: rows chart first-rank.txt full-flags bank trace ids level parts selected|selected-cached|full|full-cached|partition-only")
  let parts ← liftE (parseNat partsText)
  unless [16,32,64].contains parts do throw (IO.userError "shape parts")
  let flags ← readFlags flagPath
  let bank ← readBank bankPath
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
  let res ← replay parts flags bank rows cuts pack level handle ids (mode == "selected-cached" || mode == "full-cached")
  IO.println s!"live normal rank {level} {mode}: {repr res}"
end Berstein.HazelLiveRowReplay19

def main (args : List String) : IO Unit := Berstein.HazelLiveRowReplay19.run args
