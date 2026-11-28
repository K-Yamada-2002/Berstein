import GroupReplayInput
import Mixed39BoundPilot

namespace Berstein.Mixed39.Grouped.FullPilot
open Berstein.GraphReplay Berstein.GraphCertificate

def matchBounds (a b : QBounds) : Bool :=
  a.lo == b.lo && a.hi == b.hi

def matchTransition (old fresh : Transition) : Bool :=
  old.state == fresh.state && old.spine == fresh.spine && old.constant == fresh.constant &&
  matchBounds old.derivative fresh.derivative &&
  originalTails[fresh.lowerId]?.getD 99999 == old.lowerId &&
  originalTails[fresh.upperId]?.getD 99999 == old.upperId

def matchPair (a b : Successor) : Bool :=
  a.spine == b.spine &&
  originalExtensions[b.left]?.getD 99999 == a.left &&
  originalExtensions[b.right]?.getD 99999 == a.right

def matchVertex (a b : Vertex) : Bool :=
  originalPairs[b.pair]?.getD 99999 == a.pair && matchBounds a.band b.band &&
  a.first == b.first && a.last == b.last && a.typeMask == b.typeMask &&
  a.leftKnot == b.leftKnot && a.rightKnotEncoded == b.rightKnotEncoded

def matchArrays {α β : Type} (cmp : α → β → Bool) (orig : Array α)
    (inds : Array Nat) (view : Array β) : Bool :=
  inds.size == view.size && (List.range view.size).all fun i =>
    match (inds[i]?).bind (fun j => orig[j]?), view[i]? with
    | some a, some b => cmp a b
    | _, _ => false

def projection (input : Input) : Bool :=
  let s := input.sides[0]?.getD default
  input.states == localInput.states && input.bins == localInput.bins &&
  input.types == localInput.types && input.firstExponent == localInput.firstExponent &&
  input.bands.size == localInput.bands.size &&
  (List.range input.bands.size).all (fun i =>
    matchBounds (input.bands[i]?.getD default) (localInput.bands[i]?.getD default)) &&
  originalGridCuts.all (fun i =>
    if i < input.grid.size && i < localInput.grid.size then
      matchBounds (input.grid[i]?.getD default) (localInput.grid[i]?.getD default)
    else false) &&
  s.parity == rawSide.parity && matchBounds s.shape rawSide.shape &&
  originalTails[rawSide.anchor]?.getD 99999 == s.anchor &&
  matchArrays matchBounds s.tails originalTails rawSide.tails &&
  matchArrays matchTransition s.transitions originalExtensions rawSide.transitions &&
  matchArrays matchPair input.pairs originalPairs localInput.pairs &&
  knots input == localKnots

def sourceWitness (c : Cell) (g : Group) : Bool :=
  c.paths.any fun p =>
    p.links == g.links && p.vertices.length == g.vertices.length &&
    (p.vertices.zip g.vertices).all fun (i,j) =>
      match c.vertices[i]?, vertices[j]? with
      | some a, some b => matchVertex a b
      | _, _ => false

end Berstein.Mixed39.Grouped.FullPilot

open Berstein.GraphReplay Berstein.GraphCertificate Berstein.Mixed39.Grouped
  Berstein.Mixed39.Grouped.FullPilot

def main (args : List String) : IO UInt32 := do
  try
    if args.length != 3 then
      throw (IO.userError "usage: CheckActualPilot candidate.dat frozen.bin geometry_0.bin")
    let words := ((← IO.FS.readFile args[0]!).splitToList Char.isWhitespace).filter (· != "")
    let input ← match parseInput.run ⟨words.toArray,0⟩ with
      | .error e => throw (IO.userError e)
      | .ok (input,_) => pure input
    if !projection input then throw (IO.userError "compact geometry projection mismatches original data")
    let raw ← IO.FS.readBinFile args[1]!
    if raw.size != input.states*input.states*input.bins*input.types then
      throw (IO.userError "wrong immutable bitmap size")
    if !rows.all (checkMaskRow input raw) then throw (IO.userError "original raw bitmap mismatch")
    let bytes ← IO.FS.readBinFile args[2]!
    let cells ← match (parseGeometry 0).run ⟨bytes,0⟩ with
      | .error e => throw (IO.userError e)
      | .ok (cells,_) => pure cells
    let some cell := cells.find? (·.bin == 139) |
      throw (IO.userError "expected original cell g0/bin139 not found")
    if !groups.toList.all (sourceWitness cell) then
      throw (IO.userError "grouped paths not founded on original exporter paths")
    if !checkCell input raw 0 cell then throw (IO.userError "original stock cell rejected")
    if !vertices.toList.all (checkVertex localInput raw 0 139) then
      throw (IO.userError "stock vertices rejected on original raw mask")
    if !checkWindow (endpointLeq side side parentRatio) localInput rows 0 139 localKnots
         vertices groups.toList then throw (IO.userError "grouped pilot rejected")
    if raw[parentControlOffset]?.getD 0 != 1 || raw[childControlOffset]?.getD 0 != 1 then
      throw (IO.userError "negative-control bits were not active")
    let badParent := raw.set! parentControlOffset 0
    let badChild := raw.set! childControlOffset 0
    if rows.all (checkMaskRow input badParent) || rows.all (checkMaskRow input badChild) then
      throw (IO.userError "a corrupted bitmap incorrectly matched the extracted rows")
    if checkCell input badParent 0 cell then throw (IO.userError "stock accepted missing parent bit")
    if checkVertex localInput badChild 0 139 (atVertex 0) then
      throw (IO.userError "stock vertex accepted missing child bit")
    IO.println s!"accepted original DAT projection, tape, and raw bytes: matched_rows={rows.length}; parent_bits={selected.length}; original_paths={cell.paths.length}; grouped_paths={groups.size}; grouped_vertices={vertices.size}"
    IO.println s!"rejected original raw-byte changes at parent offset {parentControlOffset} and child offset {childControlOffset}"
    return 0
  catch e =>
    IO.eprintln s!"actual pilot: {e}"
    return 1
