import HazelRankStartReach
import HazelRankCached
import HazelRankPackIO

open Berstein.HazelRankPilot Berstein.AdaptiveHazelTraceCheck
open Berstein.HazelRankPackIO (liftE readPack)

def main (args : List String) : IO Unit := do
  let [rowsPath,firstPath] := args |
    throw (IO.userError "usage: ordinary-rows first-rank.txt")
  IO.eprintln s!"legal candidate moves: {reachMoves.length}"
  unless geometryCheck do
    let bad := reachData.filter (fun m => !moveGeometryCheck m)
    IO.eprintln s!"geometry failures: {bad.length}"
    for m in bad.take 5 do IO.eprintln s!"bad move {m.move.src} {m.move.word} {m.move.dst}: {m.bounds}"
    throw (IO.userError "geometry check failed")
  IO.eprintln "all legal move geometry accepted"
  IO.eprintln s!"ratio floor: {ratioFloor}"
  IO.eprintln s!"minima: {minima.toList}"
  unless exitReachCheck do
    let bad := reachData.filter (fun m => !exitMoveCheck m minima)
    IO.eprintln s!"exit failures: {bad.length}"
    for m in bad.take 10 do IO.eprintln s!"bad exit {m.move.src} {m.move.word} {m.move.dst}: match {exitMatch m.move}, bounds {m.bounds}"
    throw (IO.userError "exit reach check failed")
  IO.eprintln "all exit reach comparisons accepted"
  let bounds := derivedStartUpper
  unless startUpperCheck bounds do throw (IO.userError "start upper bound failed")
  IO.eprintln s!"all start upper comparisons accepted ({bounds.size} entries)"
  unless globalStartCheck bounds do
    for t in List.range 42 do
      for b in List.range 42 do
        for z in [8,9] do
          if ratioFloor ≤ startUpper bounds t b z then
            IO.eprintln s!"global start failure: {t} {b} {z} {startUpper bounds t b z}"
    throw (IO.userError "global start match bound failed")
  IO.eprintln "global start match bound ≤7 accepted"
  let rows ← liftE (parseRows (← IO.FS.readFile rowsPath))
  let (pack,records,counts) ← readPack firstPath
  unless rankStartCheck bounds pack rows do
    for l in [8,9,10,11,12,13] do
      for id in firstIds pack l do
        unless rowStartCheck bounds rows l id do
          IO.eprintln s!"rank start failure: {l} {id}"
    throw (IO.userError "rank start match bound failed")
  IO.eprintln s!"rank-conditioned start bounds accepted; records {records}, atoms {counts.foldl (· + ·) 0}"
  IO.eprintln "reach checks accepted; global guard composition and first-tree acceptance remain separate"
