import HazelBranchPackIO19

namespace Berstein.HazelBranchResidual19
open Berstein.HazelBranch19 Berstein.HazelBranchPackIO19
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveBudCoverTree

/-- The previous residual is a necessary landing when the exact point
has not acquired the requested rank. Shared endpoints are not lost:
both cumulative and residual bands are closed. -/
theorem residual_landing {base current missing : Runs}
    (hc : stepRowCheck current base missing = true) {x : ℝ}
    (hx : Covers (toBands base) x) (hn : ¬ Covers (toBands current) x) :
    Covers (toBands missing) x := (step_row_cover hc hx).resolve_left hn

def residualCheck (rows current missing : Rows) : Bool :=
  (List.range rowCount).all fun id =>
    if monitoredRow (canonicalRow rows id) then
      stepRowCheck (current[id]?.getD []) (rows[id]?.getD []) (missing[id]?.getD [])
    else (missing[id]?.getD []).isEmpty

theorem residual_row_sound {rows current missing : Rows}
    (hc : residualCheck rows current missing = true) {id : Nat} (hi : id<rowCount)
    (hm : monitoredRow (canonicalRow rows id)=true) {x : ℝ}
    (hx : Covers (canonicalNeed rows id) x)
    (hn : ¬ Covers (canonicalNeed current id) x) :
    Covers (canonicalNeed missing id) x := by
  have H := List.all_eq_true.mp hc id (List.mem_range.mpr hi)
  exact residual_landing (by simpa [hm] using H) hx hn

def run (args : List String) : IO Unit := do
  let [rowPath,firstPath,resPath] := args | throw (IO.userError "usage: rows first19.txt bres")
  let rows ← liftE (parseRows (← IO.FS.readFile rowPath))
  let f ← IO.FS.Handle.mk firstPath .read
  let g ← IO.FS.Handle.mk resPath .read
  let mut line ← f.getLine
  let mut residual ← g.getLine
  let mut current : Rows := Array.replicate rowCount []
  let mut total := 0
  for k in List.range 19 do
    let level := k+1
    let mut previous : Option Nat := none
    while !line.isEmpty do
      let (r,id,runs) ← liftE (parseFirstLine line.trimAscii.toString)
      unless r≥level do throw (IO.userError "unsorted first rank")
      if r > level then break
      if let some old := previous then
        unless old < id do throw (IO.userError "duplicate first record")
      previous := some id
      current := current.set! id (mergeRuns current[id]! runs)
      line ← f.getLine
    if level < 5 then continue
    let mut missing : Rows := Array.replicate rowCount []
    let mut previousResidual : Option Nat := none
    let mut n := 0
    let mut atoms := 0
    while !residual.isEmpty do
      let (r,id,runs) ← liftE (parseFirstLine residual.trimAscii.toString)
      unless r≥level do throw (IO.userError "unsorted residual rank")
      if r > level then break
      if let some old := previousResidual then
        unless old < id do throw (IO.userError "duplicate residual record")
      previousResidual := some id
      missing := missing.set! id runs
      n := n+1
      atoms := atoms+countAtoms runs
      residual ← g.getLine
    unless validRows missing && residualCheck rows current missing do
      throw (IO.userError s!"rank {level} residual complement rejected")
    total := total+n
    IO.println s!"rank {level}: exact complement {n} residual rows, {atoms} atoms accepted"
  unless line.isEmpty && residual.isEmpty do throw (IO.userError "trailing rank inputs")
  IO.println s!"all residual complements of levels 5..19 accepted, {total} records"

#print axioms residual_row_sound
end Berstein.HazelBranchResidual19

def main := Berstein.HazelBranchResidual19.run
