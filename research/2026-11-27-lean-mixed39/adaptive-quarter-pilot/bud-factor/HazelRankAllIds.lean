import HazelRankPackIO
import HazelRankCached

open Berstein.HazelRankPilot Berstein.AdaptiveHazelTraceCheck
open Berstein.HazelRankPackIO (liftE readPack)

def main (args : List String) : IO Unit := do
  let [first,path] := args | throw (IO.userError "usage: first-rank.txt accepted-directory")
  let (pack,records,_) ← readPack first
  let mut total := 0
  for l in List.range 13 do
    let level := l+1
    let name := if level<10 then s!"rank0{level}-accepted.ids" else s!"rank{level}-accepted.ids"
    let s ← IO.FS.readFile (path++"/"++name)
    let ids ← liftE (((s.splitOn "\n").filter (· != "")).mapM parseNat)
    unless rankIdPartitionCheck pack level [ids] do throw (IO.userError s!"rank {level}: partition rejected")
    IO.println s!"rank {level}: exact partition {ids.length} rows accepted"
    total := total+ids.length
  unless total=records do throw (IO.userError "total rank records mismatch")
  IO.println s!"all 13 exact ID partitions accepted: {total} row records; no trees checked"
