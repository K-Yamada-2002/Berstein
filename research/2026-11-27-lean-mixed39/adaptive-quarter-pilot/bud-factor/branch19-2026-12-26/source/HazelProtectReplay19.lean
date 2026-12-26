import HazelProtectOne19
import HazelAtomRank19
import HazelBranchPackIO19

namespace Berstein.HazelProtectReplay19
open Berstein.HazelProtectOne19 Berstein.HazelDuties35
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelBranchPackIO19
open Berstein.AdaptiveBudCoverTree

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

def parseJob (line : String) : Except String (Nat × Nat × Nat × List Duty) := do
  let t := parseTokens line
  unless t.size≥5 && t[0]! == "J" do throw "bad job header"
  let id ← parseNat t[1]!
  let z ← parseNat t[2]!
  let rank ← parseNat t[3]!
  let n ← parseNat t[4]!
  unless id<rowCount && z<208 && 0<rank && rank≤19 && 0<n && t.size=5+2*n do
    throw "job identity"
  let mut duties : List Duty := []
  for k in List.range n do
    let side ← parseNat t[5+2*k]!
    let w := t[6+2*k]!.toList.map (fun c => c.toNat-'0'.toNat)
    unless side≤1 && !w.isEmpty && w.all (fun d => 1≤d && d≤3) do throw "job duty"
    duties := ⟨side=1,w⟩::duties
  pure (id,z,rank,duties.reverse)

def checkedJob (flags : Flags) (rows : Rows) (cuts : Array Rat) (pack : RankPack)
    (id z rank : Nat) (duties : List Duty) (lines : Array String) : Except String Counts := do
  let row := canonicalRow rows id
  let k : Int := (id%419:Int)-419
  unless atomIn ((packFirst pack rank)[id]?.getD []) z do throw "root rank not the first atom"
  unless duties.all (fun d => (flags[id]?.getD []).any
    (fun f => f.z=z && f.side==d.side && f.word.drop f.s==d.word)) do throw "unrecognized root duty"
  let target : List Band := [((z:Rat)/208,((z+1:Nat):Rat)/208)]
  let (j,box,c,tree) ← readProof 16 row cuts lines 0 target {}
  unless box==⟨0,16,0,16,k*64,(k+1)*64⟩ && realBox 16 row cuts box==canonicalBox row id &&
    j=lines.size do throw "job root mismatch"
  unless check (checkProtect 8 flags row (packMasks pack) rank duties) (canonicalBox row id) target tree do
    throw "one-step protect tree rejected"
  pure {c with rows := 1}

def run (args : List String) : IO Unit := do
  let [rowPath,chartPath,firstPath,flagPath,tracePath] := args |
    throw (IO.userError "usage: rows chart first19 full-flags protect-pilot.trace")
  let rows ← liftE (parseRows (← IO.FS.readFile rowPath))
  let cuts ← liftE (readCutData (← IO.FS.readFile chartPath))
  let flags ← readFlags flagPath
  let f ← IO.FS.Handle.mk tracePath .read
  let mut line ← f.getLine
  let mut count := 0
  repeat
    if line.isEmpty then break
    let (id,z,rank,duties) ← liftE (parseJob line.trimAscii.toString)
    let mut lines : Array String := #[]
    line ← f.getLine
    while !line.isEmpty && !line.startsWith "J " do
      lines := lines.push line.trimAsciiEnd.toString
      line ← f.getLine
    let (pack,_,_) ← readPackAt firstPath rank
    let c ← liftE (checkedJob flags rows cuts pack id z rank duties lines)
    IO.println s!"job {id} atom {z} rank {rank}: {repr c}; {duties.length} duties cleared"
    -- The same tree with an impossible (empty) duty must be rejected.
    if (checkedJob flags rows cuts pack id z rank (⟨false,[]⟩::duties) lines).isOk then
      throw (IO.userError "malformed empty duty accepted")
    count := count+1
  unless 0<count do throw (IO.userError "no jobs")
  IO.println s!"{count} actual one-step protected jobs accepted; no recursive carry or inverse repair proven"

end Berstein.HazelProtectReplay19
def main := Berstein.HazelProtectReplay19.run
