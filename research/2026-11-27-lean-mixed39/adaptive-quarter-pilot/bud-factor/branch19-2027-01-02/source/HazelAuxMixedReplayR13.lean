import HazelAuxMixedCoverR13

/-! Diagnostic replay of ordinary donations recorded from an actual
R13 root row. The sparse supply mask contains exactly the referenced
rows of the public fixed mask, with all unlisted rows empty. This is
not a full coverage replay. -/
namespace Berstein.HazelAuxMixedReplayR13
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.HazelAuxDonorR13
open Berstein.HazelAuxGraphR13 Berstein.HazelAuxMixedCoverR13

def liftE {α} (e : Except String α) : IO α := match e with
 | .ok x => pure x
 | .error e => throw (IO.userError e)

def readRows (p : String) : IO (Array (List (Nat × Nat))) := do
  let f ← IO.FS.Handle.mk p .read
  let mut rows := Array.replicate 2627968 []
  let mut prev : Option Nat := none
  repeat
    let raw ← f.getLine
    if raw.isEmpty then break
    let t := parseTokens raw.trimAscii.toString
    unless t.size>0 && t.size%2=1 do throw (IO.userError "sparse row")
    let i ← liftE (parseNat t[0]!)
    unless i<rows.size && (match prev with | none => true | some j => decide (j < i)) do throw (IO.userError "row order")
    prev := some i
    let mut r : List (Nat × Nat) := []
    for k in [:(t.size/2)] do
      let a ← liftE (parseNat t[2*k+1]!)
      let b ← liftE (parseNat t[2*k+2]!)
      unless a<b && b≤208 do throw (IO.userError "run")
      r := (a,b)::r
    rows := rows.set! i r.reverse
  pure rows

def Qr : Rat := 1099511627776
def parseBoxLine (t : Array String) (row : RowData) : Except String Box := do
  unless t.size=10 && t[0]! = "B" do throw "box line"
  let i ← parseNat t[1]!
  let j ← parseNat t[2]!
  let s ← parseNat t[3]!
  unless i=row.i && j=row.j && s≤1 && (s=1)==row.sign do throw "box state"
  let bs ← (t.toList.drop 4).mapM parseNat
  pure ⟨(bs[0]!/Qr,bs[1]!/Qr),(bs[2]!/Qr,bs[3]!/Qr),(bs[4]!/Qr,bs[5]!/Qr)⟩

def parseDon (t : Array String) : Except String (Donated TraceDonor) := do
  unless t.size=11 do throw "donation"
  let w ← parseWord t[1]!
  let v ← parseWord t[2]!
  let i ← parseNat t[3]!
  let j ← parseNat t[4]!
  let first ← parseInt t[5]!
  let last ← parseInt t[6]!
  let a ← parseNat t[7]!
  let b ← parseNat t[8]!
  let lo ← parseNat t[9]!
  let hi ← parseNat t[10]!
  pure ⟨(lo/(208*Qr),hi/(208*Qr)),⟨w,v,i,j,first,last,(a,b)⟩⟩

def parseCond (lines : Array String) (pos : Nat) : Except String (Nat × Donated AuxMoveCert) := do
  let t := parseTokens lines[pos]!
  unless t.size=9 do throw "C header"
  let w ← parseWord t[1]!
  let v ← parseWord t[2]!
  let i ← parseNat t[3]!
  let j ← parseNat t[4]!
  let first ← parseInt t[5]!
  let last ← parseInt t[6]!
  let lo ← parseNat t[7]!
  let hi ← parseNat t[8]!
  unless -419≤first && first≤last && last<419 do throw "condition range"
  let d : TraceDonor := ⟨w,v,i,j,first,last,(0,208)⟩
  let mut bins : Array (List (Donated TraceDonor)) := #[]
  let mut p := pos+1
  for b in [:(last-first+1).toNat] do
    unless p<lines.size do throw "P EOF"
    let u := parseTokens lines[p]!
    unless u.size≥3 && u[0]! = "P" do throw "P header"
    let k ← parseInt u[1]!
    let n ← parseNat u[2]!
    unless k=first+b && u.size=3+4*n do throw "P identity"
    let mut ds := []
    for m in [:n] do
      let a ← parseNat u[3+4*m]!
      let b ← parseNat u[4+4*m]!
      let x ← parseNat u[5+4*m]!
      let y ← parseNat u[6+4*m]!
      ds := (⟨(x/(208*Qr),y/(208*Qr)),{d with band:=(a,b)}⟩ : Donated TraceDonor)::ds
    bins := bins.push ds.reverse
    p := p+1
  pure (p,⟨(lo/(208*Qr),hi/(208*Qr)),.conditioned d bins⟩)

partial def parseTree (lines : Array String) (pos : Nat) (row : RowData) (expected : Box) :
    Except String (Nat × CoverTree AuxMoveCert × Nat × Nat × Nat) := do
  unless pos<lines.size do throw "tree EOF"
  let box ← parseBoxLine (parseTokens lines[pos]!) row
  unless box=expected do throw s!"box partition mismatch at {pos}"
  let mut p := pos+1
  let mut ds := []
  let mut good := 0
  let mut bad := 0
  while p<lines.size && (lines[p]!.startsWith "D " || lines[p]!.startsWith "C ") do
    let (p1,d) ← if lines[p]!.startsWith "D " then do
        let e ← parseDon (parseTokens lines[p]!)
        pure (p+1,⟨e.band,.ordinary e.certificate⟩)
      else parseCond lines p
    if checkAuxMove row box d then
      ds := d::ds
      good := good+1
    else
      bad := bad+1
    p := p1
  unless p<lines.size do throw "tree tail"
  let t := parseTokens lines[p]!
  match t[0]! with
  | "E" => pure (p+1,.leaf ds.reverse,1,good,bad)
  | "S" =>
    unless t.size=3 do throw "split line"
    let axis ← match t[1]! with
      | "0" => pure Axis.left
      | "1" => pure Axis.right
      | "2" => pure Axis.ratio
      | _ => throw "axis"
    let k ← parseNat t[2]!
    let x : Rat := k/Qr
    let (lo,hi) := splitBox box axis x
    let (p1,l,c1,g1,b1) ← parseTree lines (p+1) row lo
    let (p2,r,c2,g2,b2) ← parseTree lines p1 row hi
    pure (p2,.split ds.reverse axis x l r,1+c1+c2,good+g1+g2,bad+b1+b2)
  | _ => throw s!"unexpected tree record {p}"

def run (args : List String) : IO Unit := do
  let [sparse,sample] := args | throw (IO.userError "usage: sparse roots.trace")
  let rows ← readRows sparse
  let lines := ((← IO.FS.readFile sample).splitOn "\n").filter (· != "") |>.toArray
  let mut pos := 0
  let mut count := 0
  let mut closedCount := 0
  let mut atoms := 0
  while pos<lines.size do
    let t := parseTokens lines[pos]!
    unless t.size=2 && t[0]! ="R" do throw (IO.userError "root header")
    let id ← liftE (parseNat t[1]!)
    unless id<2627968 do throw (IO.userError "root id")
    let row : RowData := ⟨id/419/2/56,id/419/2%56,id/419%2=1,rows⟩
    let k : Int := (id%419:Int)-419
    let b : Box := ⟨shape row.i,shape row.j,(cut k,cut (k+1))⟩
    let (p,tree,boxes,g,bad) ← liftE (parseTree lines (pos+1) row b)
    pos := p
    let need := canonicalNeed rows id
    unless !need.isEmpty do throw (IO.userError "empty parent")
    let allAtoms := (rows[id]?.getD []).foldl (fun a p=>a+p.2-p.1) 0
    let closed := check (checkAuxMove row) b need tree
    count := count+1
    if closed then
      closedCount := closedCount+1
      atoms := atoms+allAtoms
    IO.println s!"R13 row {id}: boxes {boxes}, accepted {g}, rejected {bad}, atoms {allAtoms}, full local closure {closed}"
  IO.println s!"R13 root row total {count}, full local closures {closedCount}, atoms {atoms}"
end Berstein.HazelAuxMixedReplayR13

def main (args : List String) : IO Unit := Berstein.HazelAuxMixedReplayR13.run args
