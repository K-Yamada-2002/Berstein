import HazelFlagOnly19
import HazelBranchPackIO19

namespace Berstein.HazelFlagOnlyReplay19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelProtectOne19
open Berstein.HazelBranchPackIO19 Berstein.AdaptiveBudCoverTree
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
def strictlyIncreasing : List Nat → Bool
  | a::b::rest => a < b && strictlyIncreasing (b::rest)
  | _ => true

def run (args : List String) : IO Unit := do
  let [flagPath,tracePath,idsPath] := args | throw (IO.userError "usage full-flags exact-original-trace selected-ids")
  let flags ← readFlags flagPath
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
        unless noFlagBand flags (canonicalRow #[] id) d.certificate do
          throw (IO.userError s!"fired flag in selected original row {id}")
        donors := donors+1
    else unless line.startsWith "B " || line=="E" || line=="S" do
      throw (IO.userError "foreign trace line")
  unless wanted.isEmpty && rows=ids.length do throw (IO.userError "selected row census")
  IO.println s!"flag-only: {rows} selected rows of {allRows} exact original rows, {donors} donor records, all noFlagBand true; combine only with original accepted tree receipt"

end Berstein.HazelFlagOnlyReplay19
def main := Berstein.HazelFlagOnlyReplay19.run
