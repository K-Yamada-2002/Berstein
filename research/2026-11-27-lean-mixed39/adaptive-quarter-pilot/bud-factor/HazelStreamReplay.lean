import HazelComplete
import HazelCachedCheck

/-! Streaming replay retains one proof tree at a time. A whole-table
acceptance requires exactly the sorted nonempty row set, not a sample.
The finite soundness theorem connects per-row receipts to checkAll.
The file parser and actual run remain in the runtime trust boundary. -/
namespace Berstein.AdaptiveHazelTraceCheck
open Berstein.AdaptiveBudCoverTree
open Berstein.AdaptiveHazelPacket

def RowAccepted (rows : Array (List (Nat × Nat))) (id : Nat) : Prop :=
  ∃ tree : CoverTree TraceDonor,
    let row := canonicalRow rows id
    Berstein.AdaptiveBudCoverTree.check (checkDonor row) (canonicalBox row id)
      (canonicalNeed rows id) tree = true

theorem empty_row_accepted {rows : Array (List (Nat × Nat))} {id : Nat}
    (h : (rows[id]?.getD []).isEmpty = true) : RowAccepted rows id := by
  have h' : rows[id]?.getD [] = [] := by simpa using h
  refine ⟨.leaf [],?_⟩
  simp [canonicalNeed,h',Berstein.AdaptiveBudCoverTree.check,Berstein.AdaptiveBudCoverTree.residual]

theorem checked_rows_to_all {rows : Array (List (Nat × Nat))}
    (hsize : rows.size = 1478232) (hv : validRows rows = true)
    (h : ∀ id < rows.size, RowAccepted rows id) :
    ∃ certs : Array (CoverTree TraceDonor), checkAll rows certs = true := by
  classical
  let certs := Array.ofFn (fun i : Fin rows.size => Classical.choose (h i i.isLt))
  have hcert : certs.size = rows.size := by simp [certs]
  refine ⟨certs,?_⟩
  unfold checkAll
  simp only [Bool.and_eq_true,decide_eq_true_eq]
  refine ⟨⟨⟨hsize,hcert.trans hsize⟩,hv⟩,?_⟩
  apply List.all_eq_true.mpr
  intro i hi
  have hil := List.mem_range.mp hi
  have hic : i < certs.size := by rwa [hcert]
  rw [Array.getElem?_eq_getElem hic]
  simp only [certs,Array.getElem_ofFn]
  exact Classical.choose_spec (h i hil)

theorem checked_nonempty_to_all {rows : Array (List (Nat × Nat))}
    (hs : rows.size = 1478232) (hv : validRows rows = true)
    (h : ∀ id < rows.size, (rows[id]?.getD []).isEmpty = false → RowAccepted rows id) :
    ∃ certs : Array (CoverTree TraceDonor), checkAll rows certs = true := by
  apply checked_rows_to_all hs hv
  intro id hi
  by_cases he : (rows[id]?.getD []).isEmpty = true
  · exact empty_row_accepted he
  · exact h id hi (by simpa using he)

theorem hazel_span_from_nonempty {rows : Array (List (Nat × Nat))}
    (hs : rows.size = 1478232) (hv : validRows rows = true)
    (h : ∀ id < rows.size, (rows[id]?.getD []).isEmpty = false → RowAccepted rows id)
    (es : List Berstein.HazelGuardSpan.Entry)
    (he : Berstein.HazelEntryGeometry.spanCheck (fun id => (rows[id]?.getD [])) es = true)
    {t : ℝ} (hl : (Berstein.HazelGuardSpan.lower:ℝ) ≤ t)
    (hu : t ≤ (Berstein.HazelGuardSpan.upper:ℝ)) :
    t ∈ Berstein.markovSpectrum ∩ Berstein.Perron.classicalSpectrum := by
  obtain ⟨certs,hc⟩ := checked_nonempty_to_all hs hv h
  exact Berstein.HazelComplete.hazel_span_spectra hc es he hl hu

def nonemptyIds (rows : Array (List (Nat × Nat))) : List Nat :=
  (List.range rows.size).filter (fun id => !(rows[id]?.getD []).isEmpty)

/-- A deterministic batch schedule may be resumed across runs. Concatenating
the accepted id lists and sorting must reproduce the entire nonempty
row list exactly, with no omissions or duplicates. The order in which
independent batches completed does not matter. -/
def partitionCheck (rows : Array (List (Nat × Nat))) (batches : List (List Nat)) : Bool :=
  batches.flatten.mergeSort == nonemptyIds rows

theorem partition_to_all {rows : Array (List (Nat × Nat))}
    (hs : rows.size = 1478232) (hv : validRows rows = true)
    (batches : List (List Nat)) (hp : partitionCheck rows batches = true)
    (ha : ∀ ids ∈ batches, ∀ id ∈ ids, RowAccepted rows id) :
    ∃ certs : Array (CoverTree TraceDonor), checkAll rows certs = true := by
  apply checked_nonempty_to_all hs hv
  intro id hi he
  have H : batches.flatten.mergeSort = nonemptyIds rows := by simpa [partitionCheck] using hp
  have hm : id ∈ nonemptyIds rows := by
    unfold nonemptyIds
    exact List.mem_filter.mpr ⟨List.mem_range.mpr hi,by simp [he]⟩
  rw [← H] at hm
  have hflat : id ∈ batches.flatten := List.mem_mergeSort.mp hm
  obtain ⟨ids,hids,hid⟩ := List.mem_flatten.mp hflat
  exact ha ids hids id hid

def strictlyIncreasing : List Nat → Bool
  | a::b::rest => a < b && strictlyIncreasing (b::rest)
  | _ => true

def parseIds (text : String) : Except String (List Nat) :=
  ((text.splitOn "\n").filter (· != "")).mapM parseNat

def addCounts (a b : Counts) : Counts :=
  ⟨a.rows+b.rows,a.boxes+b.boxes,a.donors+b.donors,a.leaves+b.leaves,a.splits+b.splits⟩

def checkedRow (parts : Nat) (rows : Array (List (Nat × Nat))) (cuts : Array Rat)
    (id : Nat) (lines : Array String) : IO Counts := do
  match replaySelected parts rows cuts (lines.push "") [id] with
  | .error err => throw (IO.userError s!"row {id}: {err}")
  | .ok counts => pure counts

def checkedRowCached (parts : Nat) (rows : Array (List (Nat × Nat))) (cuts : Array Rat)
    (id : Nat) (lines : Array String) (cache : AxisCache) : Except String (Counts × AxisCache) := do
  unless id < 1478232 && !(rows[id]?.getD []).isEmpty do throw "invalid demanded row"
  let ts := parseTokens lines[0]!
  if ts.size != 2 || ts[0]! != "R" || (← parseNat ts[1]!) != id then throw "row identity"
  let k : Int := (id%419:Int)-419
  let row := canonicalRow rows id
  let target := canonicalNeed rows id
  let (j,box,c,tree) ← readProof parts row cuts (lines.push "") 1 target {}
  if box != ⟨0,parts,0,parts,k*64,(k+1)*64⟩ then throw "root box"
  if realBox parts row cuts box ≠ canonicalBox row id then throw "canonical root mismatch"
  if j != lines.size then throw "trailing row trace"
  let (ok,cache') := checkCachedTree row (canonicalBox row id) target tree cache
  unless ok do throw "sound row checker rejected"
  pure ({c with rows := 1},cache')

/-- Reads one row only; returns the first line of the next row, or empty
at EOF. A blank or unexpected line is rejected by the row parser. -/
def readRow (file : IO.FS.Handle) (first : String) : IO (Array String × String) := do
  let mut lines := #[first]
  repeat
    let raw ← file.getLine
    if raw.isEmpty then return (lines,"")
    let line := raw.trimAsciiEnd.toString
    if line.startsWith "R " then return (lines,line)
    lines := lines.push line
  return (lines,"")

def streamReplay (parts : Nat) (rows : Array (List (Nat × Nat))) (cuts : Array Rat)
    (trace : IO.FS.Handle) (ids : List Nat) (cached : Bool) : IO Counts := do
  let mut first := (← trace.getLine).trimAsciiEnd.toString
  let mut totals : Counts := {}
  let mut cache : AxisCache := {}
  for id in ids do
    if first != s!"R {id}" then throw (IO.userError s!"missing/duplicate/out-of-order row {id}")
    let (lines,next) ← readRow trace first
    if cached then
      match checkedRowCached parts rows cuts id lines cache with
      | .error err => throw (IO.userError s!"row {id}: {err}")
      | .ok (n,cc) =>
        cache := cc
        totals := addCounts totals n
    else
      let n ← checkedRow parts rows cuts id lines
      totals := addCounts totals n
    first := next
    if totals.rows % 1000 == 0 then
      IO.eprintln s!"checked prefix: {totals.rows} demanded rows; last id {id}"
  unless first.isEmpty do throw (IO.userError "extra row")
  pure totals

def runStream (args : List String) : IO Unit := do
  let (base,manifest) := if args.length == 7 then (args.take 6,args[6]?) else (args,none)
  let [r,c,t,idPath,partsText,mode] := base |
    throw (IO.userError "usage: rows chart trace ids shape_parts full|selected|full-cached|selected-cached|partition-only [entry-manifest]")
  let liftE {α} (x : Except String α) : IO α := match x with
    | .ok a => pure a
    | .error e => throw (IO.userError e)
  let parts ← liftE (parseNat partsText)
  unless 1 ≤ parts && parts ≤ 128 do throw (IO.userError "shape parts")
  let rows ← liftE (parseRows (← IO.FS.readFile r))
  let cuts ← liftE (readCutData (← IO.FS.readFile c))
  -- In a combined run the span and table check use exactly the SAME
  -- parsed array, not two independently implemented file readers.
  if let some path := manifest then
    let es ← liftE (Berstein.HazelGuardSpan.parseEntries (← IO.FS.readFile path))
    unless Berstein.HazelEntryGeometry.spanCheck (fun id => (rows[id]?.getD [])) es do
      throw (IO.userError "combined entrance/guard span rejected")
    IO.println s!"combined span accepted {es.length} entries from the same table array"
  let ids ← liftE (parseIds (← IO.FS.readFile idPath))
  unless !ids.isEmpty && strictlyIncreasing ids do throw (IO.userError "ids must be nonempty, sorted and unique")
  -- This mode checks only the exhaustive ID partition. It does NOT
  -- certify any rows; their independent accepted replay receipts are
  -- required to instantiate partition_to_all.
  if mode == "partition-only" then
    unless partitionCheck rows [ids] do
      throw (IO.userError "partition requires every nonempty row exactly once")
    IO.println s!"partition-only: {ids.length} unique nonempty row ids; no row certificates checked"
    return
  let cached := mode == "full-cached" || mode == "selected-cached"
  if mode == "full" || mode == "full-cached" then
    unless ids == nonemptyIds rows do throw (IO.userError "full mode requires every nonempty row")
  else unless mode == "selected" || mode == "selected-cached" do throw (IO.userError "invalid mode")
  let file ← IO.FS.Handle.mk t IO.FS.Mode.read
  let n ← streamReplay parts rows cuts file ids cached
  IO.println s!"{mode}: {repr n}"

#print axioms checked_rows_to_all
#print axioms checked_nonempty_to_all
#print axioms hazel_span_from_nonempty
#print axioms partition_to_all
end Berstein.AdaptiveHazelTraceCheck

def main (args : List String) : IO Unit := Berstein.AdaptiveHazelTraceCheck.runStream args
