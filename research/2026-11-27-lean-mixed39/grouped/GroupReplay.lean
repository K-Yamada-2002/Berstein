import GroupReplayInput
import Mixed39GroupedGeometry

/-!
Benchmark for the grouped finite checks on the original unmodified graph data
and bitmap. The path grouping is untrusted. This does not run source-specific
semantic checks or claim a theorem for the whole interval.
-/
namespace Berstein.Mixed39.Grouped
open Berstein.GraphReplay Berstein.GraphCertificate

def knotSpan (ks : Array ℚ) (vs : Array Vertex) (p : Path) : Option QBounds := do
  let first ← p.vertices.head?
  let last ← p.vertices.getLast?
  let a ← vs[first]?
  let b ← vs[last]?
  if b.rightKnotEncoded = 0 then none else
    let lo ← ks[a.leftKnot]?
    let hi ← ks[b.rightKnotEncoded-1]?
    pure ⟨lo,hi⟩

def packPaths (input : Input) (ks : Array ℚ) (c : Cell) : List Group := Id.run do
  let mut left := c.paths.map Path.type
  let spans := c.paths.filterMap fun p => (knotSpan ks c.vertices p).map (fun span => (p,span))
  let mut out : Array Group := #[]
  for _ in [:c.paths.length] do
    if left.isEmpty then break
    let mut bestN := 0
    let mut best : Option Group := none
    for (p,s) in spans do
      let types := left.takeWhile fun t =>
        let b := input.bands[t]?.getD default
        s.lo ≤ b.lo && b.hi ≤ s.hi
      let n := types.length
      if n > bestN || (n > 0 && n = bestN &&
        p.vertices.length < (best.map fun a => a.vertices.length).getD 0) then
        bestN := n
        let lo := input.bands[types.head?.getD 0]?.getD default
        let hi := input.bands[types.getLast?.getD 0]?.getD default
        best := some ⟨⟨lo.lo,hi.hi⟩,types,p.vertices,p.links⟩
    let some group := best | return []
    out := out.push group
    left := left.drop bestN
  if !left.isEmpty then return [] else return out.toList

end Berstein.Mixed39.Grouped

open Berstein.GraphReplay Berstein.GraphCertificate Berstein.Mixed39.Grouped

def main (args : List String) : IO UInt32 := do
  try
    if args.length != 6 then
      throw (IO.userError "usage: GroupReplay input.dat frozen.bin tape_dir g_begin g_end original|grouped")
    let raw ← IO.FS.readFile args[0]!
    let words := (raw.splitToList Char.isWhitespace).filter (· != "")
    let input ← match parseInput.run ⟨words.toArray,0⟩ with
      | .error e => throw (IO.userError e)
      | .ok (input,_) => pure input
    let alive ← IO.FS.readBinFile args[1]!
    if alive.size != input.states*input.states*input.bins*input.types then
      throw (IO.userError "wrong immutable bitmap size")
    if !(alive.data.all fun b => b == 0 || b == 1) then
      throw (IO.userError "non-Boolean bitmap")
    let g0 := args[3]!.toNat?.getD (input.states*input.states)
    let g1 := args[4]!.toNat?.getD 0
    if !(g0 < g1 && g1 ≤ input.states*input.states) then
      throw (IO.userError "invalid geometry range")
    let mode := args[5]!
    if mode != "original" && mode != "grouped" then throw (IO.userError "invalid mode")
    let ks := knots input
    let mut cellsN := 0
    let mut parentN := 0
    let mut pathsN := 0
    let mut verticesN := 0
    let mut groupMs := 0
    let mut checkMs := 0
    let start ← IO.monoMsNow
    for g in [g0:g1] do
      let tape ← IO.FS.readBinFile s!"{args[2]!}/geometry_{g}.bin"
      let cells ← match (parseGeometry g).run ⟨tape,0⟩ with
        | .error e => throw (IO.userError e)
        | .ok (cells,_) => pure cells
      if cells.map Cell.bin != activeBins input alive g then
        throw (IO.userError s!"active-bin mismatch geometry={g}")
      for c in cells do
        let ts ← IO.monoMsNow
        if mode == "grouped" then
          let groups := packPaths input ks c
          pathsN := pathsN+groups.length
          verticesN := verticesN+(groups.map (·.vertices.length)).sum
          let t0 ← IO.monoMsNow
          groupMs := groupMs+(t0-ts)
          if !(checkGroupedCell input alive g ⟨c.bin,c.vertices,groups⟩) then
            throw (IO.userError s!"grouped rejection geometry={g} bin={c.bin}")
          checkMs := checkMs+((← IO.monoMsNow)-t0)
        else
          pathsN := pathsN+c.paths.length
          verticesN := verticesN+(c.paths.map (·.vertices.length)).sum
          if !(checkCell input alive g c) then
            throw (IO.userError s!"original rejection geometry={g} bin={c.bin}")
          checkMs := checkMs+((← IO.monoMsNow)-ts)
        parentN := parentN+c.paths.length
        cellsN := cellsN+1
      IO.println s!"accepted through geometry={g} mode={mode} cells={cellsN} parents={parentN} paths={pathsN} path_nodes={verticesN} time_ms={(← IO.monoMsNow)-start}"
    IO.println s!"complete geometry=[{g0},{g1}) mode={mode} cells={cellsN} parents={parentN} paths={pathsN} path_nodes={verticesN} construct_ms={groupMs} checks_ms={checkMs} elapsed_ms={(← IO.monoMsNow)-start}"
    return 0
  catch e =>
    IO.eprintln s!"grouped replay: {e}"
    return 1
