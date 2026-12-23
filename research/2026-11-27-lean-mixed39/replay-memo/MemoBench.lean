import MemoReplay
import SparseReplayInput

open Berstein.MemoReplay Berstein.SparseGrouped Berstein.GraphCertificate Berstein.SparseReplayInput

def readInput (path : String) : IO Input := do
  let raw ← IO.FS.readFile path
  let words := (raw.splitToList Char.isWhitespace).filter (· != "")
  match parseInput.run ⟨words.toArray,0⟩ with
  | .error e => throw (IO.userError e)
  | .ok (I,_) => return I

def readCells (dir : String) (g : Nat) : IO (List Cell) := do
  let bytes ← IO.FS.readBinFile s!"{dir}/geometry_{g}.bin"
  match (parseGeometry g).run ⟨bytes,0⟩ with
  | .error e => throw (IO.userError e)
  | .ok (cs,_) => return cs

def main (args : List String) : IO UInt32 := do
  if args.length != 6 then throw (IO.userError "usage: graph.dat mask.bin tapeDir lo hi old|memo")
  let i ← readInput args[0]!
  let a ← IO.FS.readBinFile args[1]!
  let lo := args[3]!.toNat!
  let hi := args[4]!.toNat!
  let mode := args[5]!
  if !(lo < hi && hi ≤ i.states*i.states) || !(mode == "old" || mode == "memo") then
    throw (IO.userError "bad scope or mode")
  if a.size != i.states*i.states*i.bins*i.types || !(a.data.all (fun b => b == 0 || b == 1)) then
    throw (IO.userError "invalid bitmap")
  let t ← IO.monoMsNow
  let mut total := 0
  let mut cells := 0
  for g in [lo:hi] do
    let cs ← readCells args[2]! g
    let good := if mode == "memo" then checkGeometryCached i a g cs else Berstein.SparseGrouped.checkGeometry i a g cs
    unless good do throw (IO.userError s!"rejected geometry {g}")
    cells := cells+cs.length
    total := total+(cs.map fun c => c.paths.length).sum
  IO.println s!"accepted through {hi-1}: {cells} cells, {total} adopted rows, elapsed_ms={(← IO.monoMsNow)-t}; mode={mode}"
  return 0
