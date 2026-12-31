import HazelLiveNeed19
import HazelBranchPackIO19
import Std.Data.HashSet.Lemmas

namespace Berstein.HazelLiveEmptyReplay19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelProtectOne19 Berstein.HazelBranchPackIO19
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

def run (args : List String) : IO Unit := do
  let [firstPath,flagPath,keysPath] := args | throw (IO.userError "usage first19 flags selected-rank-row-ids")
  let flags ← readFlags flagPath
  let f ← IO.FS.Handle.mk keysPath .read
  let mut wanted : Std.HashSet (Nat × Nat) := {}
  repeat
    let l ← f.getLine
    if l.isEmpty then break
    let [rs,is] := (parseTokens l.trimAscii.toString).toList | throw (IO.userError "selected ID")
    let r ← liftE (parseNat rs)
    let i ← liftE (parseNat is)
    unless 0<r && r≤19 && i<rowCount && !wanted.contains (r,i) do throw (IO.userError "bad selected key")
    wanted := wanted.insert (r,i)
  unless wanted.size>0 do throw (IO.userError "no selected keys")
  let f ← IO.FS.Handle.mk firstPath .read
  let mut seen : Std.HashSet (Nat × Nat) := {}
  let mut prev : Option (Nat × Nat) := none
  let mut total := 0
  repeat
    let l ← f.getLine
    if l.isEmpty then break
    let (r,i,runs) ← liftE (parseFirstLine l.trimAscii.toString)
    if let some (s,j) := prev then
      unless s < r || (s = r && j < i) do throw (IO.userError "unordered first record")
    prev := some (r,i)
    total := total+1
    if wanted.contains (r,i) then
      unless !runs.isEmpty && (liveNeed flags i runs).isEmpty do
        throw (IO.userError s!"nonempty live need {r} {i}")
      seen := seen.insert (r,i)
  unless total=5945479 && seen.size=wanted.size do throw (IO.userError "missing first records")
  IO.println s!"live-empty replay: {seen.size} exact first records checked; all {total} source records parsed; no live atom remains"
end Berstein.HazelLiveEmptyReplay19

def main := Berstein.HazelLiveEmptyReplay19.run
