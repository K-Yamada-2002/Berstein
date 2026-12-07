import R39Receipt
import SparseReplayInput

namespace Berstein.R39AtlasIO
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

end Berstein.R39AtlasIO

open Berstein.R39AtlasIO Berstein.SemanticAtlas Berstein.SparseReplayInput
open Berstein.GraphCertificate Berstein.GuardCases Berstein.GuardTree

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
    if !checkAtlas I D Berstein.R39Guard.p0 then
      for i in [:D.labels.size] do
        if !checkLabel D i then throw (IO.userError s!"label {i} rejected")
      for i in [:I.bins+1] do
        if !checkCut I i then throw (IO.userError s!"grid cut {i} rejected")
      for i in [:I.types] do
        if !checkBand I i then throw (IO.userError s!"band {i} rejected")
      for i in [:I.states] do
        if !checkSide I D i then throw (IO.userError s!"side {i} rejected")
        for e in [:I.extensions] do
          if !checkTransition I D Berstein.R39Guard.p0 i e then throw (IO.userError s!"transition {i}/{e} rejected")
      throw (IO.userError "invalid global atlas")
    unless Berstein.SymmetricRoot.checkGrafts I D alive Berstein.R39Guard.p0
        Berstein.R39Guard.span39 Berstein.R39Guard.roots39 do
      throw (IO.userError "#39 physical entries rejected")
    unless Berstein.SymmetricRoot.checkGrafts I D alive Berstein.R39Guard.p0
        Berstein.R39Guard.span42 Berstein.R39Guard.roots42 do
      throw (IO.userError "#42 physical entries rejected")
    IO.println "all 49 #39 entrances and the 3 #42 entrances accepted against one atlas and bitmap"
    let pos := (0 * I.bins + 139) * I.types + 4
    unless alive[pos]?.getD 0 == 1 do throw (IO.userError "expected physical atom did not match")
    if Berstein.SymmetricRoot.checkGrafts I D (alive.set! pos 0) Berstein.R39Guard.p0
        Berstein.R39Guard.span39 Berstein.R39Guard.roots39 then
      throw (IO.userError "cleared physical atom survived the #39 check")
    let D1 := {D with extendBy := D.extendBy.set! 1 [three,three,three]}
    if checkAtlas I D1 Berstein.R39Guard.p0 then throw (IO.userError "mutated word survived")
    let D2 := {D with tags := D.tags.set! 9 (some (.rat 1234567))}
    if checkAtlas I D2 Berstein.R39Guard.p0 then throw (IO.userError "mutated tag survived")
    IO.println s!"outward atlas and the single physical graft accepted, labels={D.labels.size} states={I.states} extensions={I.extensions} elapsed_ms={(← IO.monoMsNow)-ts}; mutated word, common tag and cleared root atom rejected"
    return 0
  catch e =>
    IO.eprintln s!"atlas replay: {e}"
    return 1
