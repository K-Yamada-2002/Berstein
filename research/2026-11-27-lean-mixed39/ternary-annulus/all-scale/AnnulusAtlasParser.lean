import TernaryAnnulusGuard
import TernaryAnnulusFinite
import TernaryAnnulusAtlasLabels
import TernaryAnnulusActualWords
import SemanticAtlas
import SparseReplayInput

namespace Berstein.TernaryAnnulusAtlasIO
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

end Berstein.TernaryAnnulusAtlasIO

open Berstein.TernaryAnnulusAtlasIO Berstein.SemanticAtlas Berstein.SparseReplayInput
open Berstein.GraphCertificate Berstein.GuardCases Berstein.GuardTree

