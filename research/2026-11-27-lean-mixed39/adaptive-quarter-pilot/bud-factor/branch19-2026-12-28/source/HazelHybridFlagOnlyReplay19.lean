import HazelHybridFlagOnly19
import HazelBranchPackIO19

namespace Berstein.HazelHybridFlagOnlyReplay19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelProtectOne19
open Berstein.HazelBranchPackIO19 Berstein.AdaptiveBudCoverTree
open Berstein.HazelHybridSafe19 Berstein.HazelDuties35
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

/-- Scan every donor of the exact emitted trace. Only selected row
IDs are tested; an original full native geometry receipt for the same
trace and a matching ID set are required to combine the acceptance.
No geometry acceptance is inferred from this parser alone. -/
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

def run (args : List String) : IO Unit := do
  let [flagPath,bankPath,tracePath,idsPath] := args | throw (IO.userError "usage full-flags bank exact-original-trace selected-ids")
  let flags ← readFlags flagPath
  let bank ← readBank bankPath
  let ids ← liftE (((← IO.FS.readFile idsPath).splitOn "\n").filter (· != "") |>.mapM parseNat)
  unless !ids.isEmpty && strictlyIncreasing ids do throw (IO.userError "selected ids")
  let mut wanted := ids
  let f ← IO.FS.Handle.mk tracePath .read
  let mut selected := false
  let mut id := 0
  let mut previous : Option Nat := none
  let mut rows := 0
  let mut allRows := 0
  let mut donors := 0
  repeat
    let raw ← f.getLine
    if raw.isEmpty then break
    let line := raw.trimAsciiEnd.toString
    if line.startsWith "R " then
      let t := parseTokens line
      unless t.size=2 do throw (IO.userError "trace row header")
      id ← liftE (parseNat t[1]!)
      unless id<rowCount do throw (IO.userError "trace row range")
      if let some p := previous then
        unless p < id do throw (IO.userError "original trace order")
      previous := some id
      allRows := allRows+1
      selected := false
      if let w::ws := wanted then
        if w < id then throw (IO.userError "missing selected row")
        if w=id then
          selected := true
          wanted := ws
          rows := rows+1
          if rows%10000==0 then IO.eprintln s!"selected prefix {rows}, current row {id}"
    else if line.startsWith "D " then
      unless previous.isSome do throw (IO.userError "donor before row")
      if selected then
        let d ← liftE (readDonor (parseTokens line))
        unless hybridBand flags bank (canonicalRow #[] id) d.certificate do
          throw (IO.userError s!"unprotected flag in selected original row {id}")
        donors := donors+1
    else unless line.startsWith "B " || line=="E" || line=="S" do
      throw (IO.userError "foreign trace line")
  unless wanted.isEmpty && rows=ids.length do throw (IO.userError "selected row census")
  IO.println s!"hybrid-only: {rows} selected rows of {allRows} exact original rows, {donors} donor records, all hybridBand true; combine only with original accepted tree receipt"

end Berstein.HazelHybridFlagOnlyReplay19
def main := Berstein.HazelHybridFlagOnlyReplay19.run
