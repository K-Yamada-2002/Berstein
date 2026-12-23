import MemoReplay
import SparseReplayInput

namespace Berstein.MemoStream
open Berstein.MemoReplay Berstein.GraphCertificate Berstein.SparseReplayInput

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

def checkRange (i : Input) (a : ByteArray) (dir : String) (lo hi : Nat) : IO String := do
  if !(lo < hi && hi ≤ i.states*i.states) then
    throw (IO.userError "bad geometry range")
  let t ← IO.monoMsNow
  let mut rows := 0
  let mut cells := 0
  for g in [lo:hi] do
    let cs ← readCells dir g
    unless checkGeometryCached i a g cs do
      throw (IO.userError s!"rejected geometry {g}")
    cells := cells+cs.length
    rows := rows+(cs.map fun c => c.paths.length).sum
  return s!"accepted through {hi-1}: {cells} cells, {rows} adopted rows, elapsed_ms={(← IO.monoMsNow)-t}; grouped=true; memo=true"

def run (args : List String) : IO UInt32 := do
  if args.length != 2 then throw (IO.userError "usage: MemoStream.lean graph.dat adopted.bin")
  let i ← readInput args[0]!
  let a ← IO.FS.readBinFile args[1]!
  if a.size != i.states*i.states*i.bins*i.types then
    throw (IO.userError "invalid bitmap length")
  -- ByteArray's ForIn indexes packed bytes. Calling Array.all on a.data
  -- expands the complete bitmap to boxed storage first.
  for b in a do
    if b != 0 && b != 1 then throw (IO.userError "nonbinary bitmap byte")
  let input ← IO.getStdin
  let output ← IO.getStdout
  output.putStrLn s!"ready states={i.states} bins={i.bins} types={i.types} bytes={a.size}"
  output.flush
  repeat
    let line ← input.getLine
    if line.isEmpty then break
    match (line.splitToList Char.isWhitespace).filter (· != "") with
    | ["quit"] => break
    | [lo,hi,p] =>
      let response ← checkRange i a p lo.toNat! hi.toNat!
      output.putStrLn response
      output.flush
    | _ => throw (IO.userError "expected lo hi tapeDir, or quit")
  return 0
end Berstein.MemoStream

def main := Berstein.MemoStream.run
