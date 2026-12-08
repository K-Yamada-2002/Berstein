import Short313Roots
import SparseReplayInput

namespace Berstein.Short313AtlasIO
open Berstein.GuardCases Berstein.GuardTree HallRay.ContinuedFraction
open Berstein.SemanticAtlas Berstein.PeriodicLabels Berstein.TagPolynomial
open Berstein.SparseReplayInput Berstein.GraphCertificate

def pq (c : Char) : Option PartialQuotient :=
  match c with | '1' => some one | '2' => some two | '3' => some three | _ => none

def word : TextParser Word := do
  let s ← token
  if s == "-" then return []
  let some w := s.toList.mapM pq | throw "nonternary word"
  pure w

def rat : TextParser ℚ := do
  let n ← integer
  let d ← natural
  if d = 0 then throw "zero rational denominator"
  return (n : ℚ)/d

def parseAtlas : TextParser Atlas := do
  if (← token) != "TERNARY_ATLAS_V1" then throw "bad atlas marker"
  let n ← natural
  let mut labels := #[]
  let mut boxes := #[]
  for _ in [:n] do
    let z : Label := ⟨← word,← word⟩
    if z.per.isEmpty then throw "empty period"
    labels := labels.push z
    boxes := boxes.push (encloseLabel z 32)
  let s ← natural
  let mut sides := #[]
  for _ in [:s] do
    let w := (← word).map Subtype.val
    let b : QBounds := ⟨← rat,← rat⟩
    let k ← natural
    let mut idx := #[]
    for _ in [:k] do
      idx := idx.push (← natural)
    sides := sides.push ⟨w,b,idx⟩
  let e ← natural
  let mut exts := #[]
  for _ in [:e] do
    exts := exts.push (← word)
  let m ← natural
  let mut tags := #[]
  for _ in [:m] do
    let v ← token
    let t ← match v with
      | "none" => pure none
      | "rat" => pure (some (.rat (← natural)))
      | "poly" => do
          let P : Quadratic := ⟨← integer,← integer,← integer⟩
          pure (some (.quad P (← flag)))
      | _ => throw "bad tag"
    tags := tags.push t
  let a ← get
  if a.pos != a.words.size then throw "extra input token"
  pure ⟨labels,boxes,sides,exts,tags⟩

def load {α : Type} (path : String) (parser : TextParser α) : IO α := do
  let data ← IO.FS.readFile path
  match parser.run ⟨((data.splitToList Char.isWhitespace).filter (· != "")).toArray,0⟩ with
  | .error e => throw (IO.userError s!"{path}: {e}")
  | .ok (a,_) => return a

end Berstein.Short313AtlasIO

open Berstein.Short313AtlasIO Berstein.SemanticAtlas Berstein.SparseReplayInput
open Berstein.GraphCertificate Berstein.GuardCases Berstein.GuardTree

def short313Profile : Profile := ⟨[], [], [[3,1,3]], 447213595499959/100000000000000⟩

def main (args : List String) : IO UInt32 := do
  try
    if args.length != 3 then throw (IO.userError "usage: graph.dat atlas.dat adopted.bin")
    let I ← load args[0]! parseInput
    let D ← load args[1]! parseAtlas
    let alive ← IO.FS.readBinFile args[2]!
    if alive.size != I.states*I.states*I.bins*I.types then throw (IO.userError "bad bitmap size")
    let ts ← IO.monoMsNow
    unless (List.range I.states).all (fun i => Berstein.SparseGraph.checkRatios (Berstein.TernaryGraphLift.side I i)) do
      throw (IO.userError "failed ratio-cache validation")
    IO.println s!"checked all {I.states} ratio caches from the graph input"
    if !checkAtlas I D short313Profile then
      for i in [:D.labels.size] do
        if !checkLabel D i then throw (IO.userError s!"label {i} rejected")
      for i in [:I.bins+1] do
        if !checkCut I i then throw (IO.userError s!"grid cut {i} rejected")
      for i in [:I.types] do
        if !checkBand I i then throw (IO.userError s!"band {i} rejected")
      for i in [:I.states] do
        if !checkSide I D i then throw (IO.userError s!"side {i} rejected")
        for e in [:I.extensions] do
          if !checkTransition I D short313Profile i e then throw (IO.userError s!"transition {i}/{e} rejected")
      throw (IO.userError "invalid global atlas")
    unless Berstein.TernaryAnnulus.WideRoot.coveredWide I D alive short313Profile
        Berstein.Short313Roots.span Berstein.Short313Roots.roots do
      for (r,j) in Berstein.Short313Roots.roots.zipIdx do
        unless Berstein.TernaryAnnulus.WideRoot.checkWideRoot I D alive short313Profile r.root r.types do
          throw (IO.userError s!"physical entrance {j} rejected")
      throw (IO.userError "entrances fail to cover the rational span")
    if Berstein.TernaryAnnulus.WideRoot.coveredWide I D (alive.set! 1727614 0) short313Profile
        Berstein.Short313Roots.span Berstein.Short313Roots.roots then
      throw (IO.userError "removed floor atom survived")
    IO.println "all 126 physical grafts accepted and cover the full rational span; erased floor atom rejected"
    let altered := {D with extendBy := D.extendBy.set! 1 [three,one,three]}
    if checkAtlas I altered short313Profile then
      throw (IO.userError "mutated extension survived")
    if checkAtlas I {D with tags := D.tags.set! 1 (some (.rat 1234567))} short313Profile then
      throw (IO.userError "mutated tag survived")
    IO.println s!"single-313 semantic atlas accepted: labels={D.labels.size} states={I.states} extensions={I.extensions}, elapsed_ms={(← IO.monoMsNow)-ts}; mutated word and tag rejected"
    return 0
  catch e =>
    IO.eprintln s!"atlas replay: {e}"
    return 1
