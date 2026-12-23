import HazelEntryGeometry
import HazelChartSemantics

namespace Berstein.HazelEntryGeometry
open Berstein.HazelGuardSpan
open Berstein.ExactTailChart

def spanCheck (rows : Nat → List (Nat × Nat)) (es : List Entry) : Bool :=
  !es.isEmpty && es.all (geometryCheck rows) && chainCheck lower upper es

/-- The verified entry and guard data are sufficient once the closed
width-table realization theorem is provided. No unproved closure is hidden
in this checker or declared as an axiom. -/
theorem span_from_closure {rows : Nat → List (Nat × Nat)} (hc : ClosurePremise rows)
    (es : List Entry) (h : spanCheck rows es = true) {t : ℝ}
    (hl : (lower:ℝ) ≤ t) (hu : t ≤ (upper:ℝ)) :
    t ∈ Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  simp only [spanCheck,Bool.and_eq_true] at h
  have hn : es ≠ [] := by intro he; rw [he] at h; simp at h
  apply guarded_span es hn h.2 _ hl hu
  intro e he x hx hy
  exact geometry_sound hc e (List.all_eq_true.mp h.1.2 e he) hx hy

def parsePairs : List Nat → Option (List (Nat × Nat))
  | [] => some []
  | a::b::rest => if a < b && b ≤ 208 then (parsePairs rest).map (fun z => (a,b)::z) else none
  | _ => none

def parseRow (s : String) : Option (List (Nat × Nat)) := do
  let ts := (s.splitOn " ").filter (· != "")
  let ns ← ts.mapM String.toNat?
  parsePairs ns

def rowsAt (raw : Array String) (i : Nat) : List (Nat × Nat) :=
  (parseRow (raw[i]?.getD "")).getD []

def run (args : List String) : IO Unit := do
  let [manifestPath,rowsPath] := args | throw (IO.userError "manifest and rows path required")
  let es ← match parseEntries (← IO.FS.readFile manifestPath) with
    | .error err => throw (IO.userError err)
    | .ok xs => pure xs
  let raw := ((← IO.FS.readFile rowsPath).splitOn "\n").toArray
  unless raw.size == 1478233 && raw.back! == "" do
    throw (IO.userError "row count")
  let rows := rowsAt raw
  for e in es do
    unless entryCheck e do throw (IO.userError s!"entry geometry failed {e.row}")
    unless heightCheck e do throw (IO.userError s!"entry height failed {e.row}")
    unless (rows e.row).contains (e.loCell,e.hiCell) do
      throw (IO.userError s!"entry mask failed {e.row}")
  unless spanCheck rows es do throw (IO.userError "combined checker")
  IO.println s!"accepted {es.length} entrance bindings, exact shape/ratio/height checks and guard chain"
  -- Check geometry independent of the vector of guard trees.
  let some e := es.head? | throw (IO.userError "empty entries")
  unless !(entryCheck {e with row := e.row+1}) do throw (IO.userError "bad row accepted")
  unless !(entryCheck {e with left := [1]}) do throw (IO.userError "bad word accepted")
  unless !(heightCheck {e with low := 0}) do throw (IO.userError "bad height accepted")
  unless !(geometryCheck (fun i => if i == e.row then [] else rows i) e) do
    throw (IO.userError "missing row accepted")
  IO.println "four geometry mutation controls rejected"

#print axioms span_from_closure
end Berstein.HazelEntryGeometry
