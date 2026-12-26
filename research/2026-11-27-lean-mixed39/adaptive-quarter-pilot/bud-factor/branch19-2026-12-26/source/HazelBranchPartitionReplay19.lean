import HazelBranchPackIO19

namespace Berstein.HazelBranchPartitionReplay19
open Berstein.HazelBranch19 Berstein.HazelBranchPackIO19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket

def layerCheck (rows old current gain : Rows) : Bool :=
  (List.range rowCount).all fun id =>
    let a := old[id]?.getD []
    let b := current[id]?.getD []
    let g := gain[id]?.getD []
    stepRowCheck a b g &&
      (if monitoredRow (canonicalRow rows id) then runsSubsumed b (rows[id]?.getD [])
       else b.isEmpty && g.isEmpty)

theorem decomposed_step (p : RankPack) (rows : Rows) :
    stepCheck p rows = (List.range 19).all (fun l =>
      layerCheck rows (packMasks p l) (packMasks p (l+1)) (packFirst p (l+1))) := by rfl

def run (args : List String) : IO Unit := do
  let [rowPath,firstPath] := args | throw (IO.userError "usage: rows first19.txt")
  let rows ← liftE (parseRows (← IO.FS.readFile rowPath))
  let f ← IO.FS.Handle.mk firstPath .read
  let mut line ← f.getLine
  let mut current : Rows := Array.replicate rowCount []
  let mut records := 0
  let mut atoms := 0
  for k in List.range 19 do
    let level := k+1
    let mut gain : Rows := Array.replicate rowCount []
    let mut ids : List Nat := []
    let mut previous : Option Nat := none
    let mut newAtoms := 0
    while !line.isEmpty do
      let (r,id,runs) ← liftE (parseFirstLine line.trimAscii.toString)
      unless r≥level do throw (IO.userError "unsorted rank")
      if r>level then break
      if let some old := previous then
        unless old < id do throw (IO.userError "duplicate or unsorted row")
      previous := some id
      gain := gain.set! id runs
      ids := id::ids
      newAtoms := newAtoms+countAtoms runs
      line ← f.getLine
    let mut next := current
    for id in ids do
      next := next.set! id (mergeRuns current[id]! gain[id]!)
    unless validRows current && validRows gain && validRows next do
      throw (IO.userError s!"invalid runs in rank {level}")
    unless layerCheck rows current next gain do
      throw (IO.userError s!"layer {level} rejected")
    records := records+ids.length
    atoms := atoms+newAtoms
    IO.println s!"rank {level}: {ids.length} first records, {newAtoms} atoms, layer accepted"
    current := next
  unless line.isEmpty do throw (IO.userError "trailing first-rank data")
  unless (List.range rowCount).all (fun id =>
      if monitoredRow (canonicalRow rows id) then
        runsSubsumed (rows[id]?.getD []) (current[id]?.getD [])
      else true) do throw (IO.userError "full maximum rank mask rejected")
  unless stepRowCheck [(0,1)] [(0,2)] [(1,2)] do throw (IO.userError "positive endpoint control")
  if stepRowCheck [(0,1)] [(0,2)] [] then throw (IO.userError "missing first band")
  if stepRowCheck [(0,1)] [(0,2)] [(0,2)] then throw (IO.userError "overlap")
  if stepRowCheck [(0,1)] [(1,2)] [(1,2)] then throw (IO.userError "lost band")
  IO.println s!"accepted all nineteen layer partitions, {records} first records, {atoms} atoms; no trees checked"

end Berstein.HazelBranchPartitionReplay19

def main := Berstein.HazelBranchPartitionReplay19.run
