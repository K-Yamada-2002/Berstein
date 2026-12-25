import HazelRankFirstBound

/-! Selected local rank-1 / rank-2 replay. The rank mask is a candidate
input, not assumed proved. Every donor is checked by the ordinary sound
checker and the extra rank membership test. This does not establish the
global simultaneous periodic strategy. -/
namespace Berstein.HazelRankCapReplayPilot
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.HazelRankPilot

def parseRankRows (s : String) : Except String (Array (List (Nat × Nat))) := do
  let mut out := #[]
  for line in (s.splitOn "\n").toArray do
    if out.size = 1478232 then
      if line != "" then throw "extra rank rows"
    else
      let t := parseTokens line
      if t.size % 2 != 0 then throw "odd rank row"
      let mut row := []
      for k in List.range (t.size/2) do
        let a ← Berstein.AdaptiveHazelTraceCheck.parseNat t[2*k]!
        let b ← Berstein.AdaptiveHazelTraceCheck.parseNat t[2*k+1]!
        if !(a<b && b≤208) then throw "invalid rank band"
        row := (a,b)::row
      out := out.push row.reverse
  unless out.size = 1478232 && validRows out do throw "invalid rank mask"
  pure out

def treeDonors : CoverTree TraceDonor → List (Donated TraceDonor)
  | .leaf ds => ds
  | .split ds _ _ a b => ds ++ treeDonors a ++ treeDonors b

def parseIdList (s : String) : Except String (List Nat) :=
  ((s.splitOn "\n").filter (· != "")).mapM Berstein.AdaptiveHazelTraceCheck.parseNat

def liftE {α} (x : Except String α) : IO α :=
  match x with
  | .ok x => pure x
  | .error e => throw (IO.userError e)

def pilot (args : List String) : IO Unit := do
  let [r,c,m,t,idpath,levelText,depPath] := args |
    throw (IO.userError "usage: rows chart rank-mask trace ids level dependency-output")
  let rows ← liftE (parseRows (← IO.FS.readFile r))
  let cuts ← liftE (readCutData (← IO.FS.readFile c))
  let rankOne ← liftE (parseRankRows (← IO.FS.readFile m))
  let level ← liftE (Berstein.AdaptiveHazelTraceCheck.parseNat levelText)
  unless level = 1 || level = 2 do throw (IO.userError "pilot only 1/2")
  let masks : RankMasks := fun l => if l=1 then rankOne else #[]
  let lines := ((← IO.FS.readFile t).splitOn "\n").toArray
  let ids ← liftE (parseIdList (← IO.FS.readFile idpath))
  unless !ids.isEmpty && ids == ids.mergeSort.eraseDups do throw (IO.userError "bad ids")
  let mut pos := 0
  let mut allDeps : List Nat := []
  let mut donors := 0
  let mut kept := 0
  let mut empty := 0
  for id in ids do
    unless id < 1478232 && lines[pos]! == s!"R {id}" do throw (IO.userError "row identity")
    let row := canonicalRow rows id
    let target := canonicalNeed (if level=1 then rankOne else rows) id
    unless !target.isEmpty do throw (IO.userError "empty rank target")
    let (next,box,_,tree) ← liftE (readProof 16 row cuts lines (pos+1) target {})
    let k : Int := (id%419:Int)-419
    unless box == ⟨0,16,0,16,k*64,(k+1)*64⟩ && realBox 16 row cuts box == canonicalBox row id do
      throw (IO.userError "canonical root mismatch")
    unless check (cappedRankDonor row masks level) (canonicalBox row id) target tree do
      throw (IO.userError s!"rank row {id}: checker rejected")
    let ds := treeDonors tree
    for don in ds do
      donors := donors+1
      let d := don.certificate
      if d.left.isEmpty && d.right.isEmpty then empty := empty+1
      if keepsCycle row d then
        kept := kept+1
        for j in List.range (d.last-d.first+1).toNat do
          allDeps := rowId (d.first+j) d.i d.j (actualParity row d) :: allDeps
    pos := next
  unless lines[pos]! == "" && pos+1 == lines.size do throw (IO.userError "extra trace")
  let deps := allDeps.mergeSort.eraseDups
  IO.FS.writeFile depPath (String.join (deps.map (fun i => s!"{i}\n")))
  IO.println s!"rank-pilot: level {level}; rows {ids.length}; donors {donors}; keeps {kept}; empty digits {empty}; rank-one deps {deps.length}"

end Berstein.HazelRankCapReplayPilot

def main (args : List String) : IO Unit := Berstein.HazelRankCapReplayPilot.pilot args
