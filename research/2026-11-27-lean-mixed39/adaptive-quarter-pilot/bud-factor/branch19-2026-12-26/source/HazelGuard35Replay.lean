import HazelGuard35

namespace Berstein.HazelGuard35Replay
open Berstein.HazelGuard35

def parseManifest (s : String) : Except String Manifest := do
  let lines := ((s.splitOn "\n").filter (· != "")).toArray
  unless lines.size=71 do throw "expected 71 guard records"
  let mut bulk := ""
  let mut right : Array String := #[]
  let mut left : Array String := #[]
  for i in List.range 71 do
    let [side,k,enc] := (lines[i]!.splitOn " ").filter (· != "") |
      throw "bad guard record"
    let some ctr := k.toNat? | throw "bad center"
    if i=0 then
      unless side="B" && ctr=0 do throw "bulk record"
      bulk := enc
    else if i≤35 then
      unless side="R" && ctr=i do throw "right guard order"
      right := right.push enc
    else
      unless side="L" && ctr=i-35 do throw "left guard order"
      left := left.push enc
  pure ⟨bulk,right,left⟩

def run (args : List String) : IO Unit := do
  let [path] := args | throw (IO.userError "usage: guard35.txt")
  let raw ← IO.FS.readFile path
  let m ← match parseManifest raw with
    | .ok m => pure m
    | .error e => throw (IO.userError e)
  unless allGuards m do throw (IO.userError "guard35 rejected")
  IO.println "all 71 radius-35 cases accepted (bulk + 35 on each side)"
  if allGuards {m with bulk := "."} then throw (IO.userError "false bulk leaf accepted")
  if allGuards {m with right := #[]} then throw (IO.userError "missing near guards accepted")
  if allGuards {m with left := m.left.set! 34 (m.left[34]!++".")} then
    throw (IO.userError "malformed trailing tree accepted")
  IO.println "false bulk leaf, missing near guards and malformed trailing tree rejected"

end Berstein.HazelGuard35Replay

def main (args : List String) : IO Unit := Berstein.HazelGuard35Replay.run args
