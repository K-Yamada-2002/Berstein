import HazelAuxCachedR13

/-! Diagnostic replay of ordinary donations recorded from an actual
R13 root row. The sparse supply mask contains exactly the referenced
rows of the public fixed mask, with all unlisted rows empty. This is
not a full coverage replay. -/
namespace Berstein.HazelAuxPersistentReplayR13
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree Berstein.HazelAuxDonorR13
open Berstein.HazelAuxGraphR13 Berstein.HazelAuxCachedR13

def liftE {α} (e : Except String α) : IO α := match e with
 | .ok x => pure x
 | .error e => throw (IO.userError e)

def readRows (p : String) : IO (Array (List (Nat × Nat))) := do
  let f ← IO.FS.Handle.mk p .read
  let mut rows : Array (List (Nat × Nat)) := #[]
  repeat
    let raw ← f.getLine
    if raw.isEmpty then break
    unless rows.size<2627968 do throw (IO.userError "extra R13 row")
    let t := parseTokens raw.trimAscii.toString
    unless t.size%2=0 do throw (IO.userError "odd full row")
    let mut r : List (Nat × Nat) := []
    for k in [:(t.size/2)] do
      let a ← liftE (parseNat t[2*k]!)
      let b ← liftE (parseNat t[2*k+1]!)
      unless a<b && b≤208 do throw (IO.userError "bad full run")
      r := (a,b)::r
    rows := rows.push r.reverse
    if rows.size%500000=0 then IO.eprintln s!"parsed {rows.size} full rows"
  unless rows.size=2627968 do throw (IO.userError "incomplete R13 row table")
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

partial def parseTree (lines : Array String) (pos : Nat) (row : RowData) (expected : Box) (c : AxisCache) :
    Except String (Nat × CoverTree TraceDonor × Nat × Nat × Nat × AxisCache) := do
  unless pos<lines.size do throw "tree EOF"
  let box ← parseBoxLine (parseTokens lines[pos]!) row
  unless box=expected do throw s!"box partition mismatch at {pos}"
  let mut p := pos+1
  let mut ds := []
  let mut cache := c
  let mut good := 0
  let mut bad := 0
  while p<lines.size && lines[p]!.startsWith "D " do
    let d ← parseDon (parseTokens lines[p]!)
    let (ok,c1) := cachedAuxDonor row box d cache
    cache := c1
    if ok then
      ds := d::ds
      good := good+1
    else bad := bad+1
    p := p+1
  unless p<lines.size do throw "tree tail"
  let t := parseTokens lines[p]!
  match t[0]! with
  | "E" => pure (p+1,.leaf ds.reverse,1,good,bad,cache)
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
    let (p1,l,c1,g1,b1,cache1) ← parseTree lines (p+1) row lo cache
    let (p2,r,c2,g2,b2,cache2) ← parseTree lines p1 row hi cache1
    pure (p2,.split ds.reverse axis x l r,1+c1+c2,good+g1+g2,bad+b1+b2,cache2)
  | _ => throw s!"unexpected tree record {p}"


def replayBatch (rows : Array (List (Nat × Nat))) (sample : String) (start stop : Nat)
    (c : AxisCache) : IO AxisCache := do
  let lines := ((← IO.FS.readFile sample).splitOn "\n").filter (· != "") |>.toArray
  let mut pos := 0
  let mut count := 0
  let mut atoms := 0
  let mut donors := 0
  let mut boxes := 0
  let mut cache := c
  while pos<lines.size do
    let t := parseTokens lines[pos]!
    unless t.size=2 && t[0]! ="R" do throw (IO.userError "root header")
    let id ← liftE (parseNat t[1]!)
    unless id=start+count && id<stop && id<2627968 do throw (IO.userError "row identity/omission")
    let row : RowData := ⟨id/419/2/56,id/419/2%56,id/419%2=1,rows⟩
    let k : Int := (id%419:Int)-419
    let b : Box := ⟨shape row.i,shape row.j,(cut k,cut (k+1))⟩
    let (p,tree,n,g,bad,c1) ← liftE (parseTree lines (pos+1) row b cache)
    pos := p
    cache := c1
    let need := canonicalNeed rows id
    let allAtoms := (rows[id]?.getD []).foldl (fun a p=>a+p.2-p.1) 0
    let (closed,c2) := cachedAuxTree row b need tree cache
    cache := c2
    unless closed && bad=0 do throw (IO.userError s!"row {id} incomplete; rejected {bad}")
    count := count+1
    boxes := boxes+n
    donors := donors+g
    atoms := atoms+allAtoms
    if count%1000=0 then IO.eprintln s!"prefix {count} last {id}"
  unless start+count=stop do throw (IO.userError "batch missing rows")
  IO.println s!"BATCH {start} {stop}: rows {count}, boxes {boxes}, donors {donors}, atoms {atoms}, rejected 0"
  pure cache

def run (args : List String) : IO Unit := do
  let [full,manifest] := args | throw (IO.userError "usage: full-mask manifest")
  let rows ← readRows full
  let f ← IO.FS.Handle.mk manifest .read
  let mut cache : AxisCache := {}
  let mut prev : Option Nat := none
  repeat
    let raw ← f.getLine
    if raw.isEmpty then break
    let t := parseTokens raw.trimAscii.toString
    unless t.size=3 do throw (IO.userError "manifest")
    let lo ← liftE (parseNat t[0]!)
    let hi ← liftE (parseNat t[1]!)
    unless lo<hi && hi≤2627968 && (match prev with | none=>true | some q=>q==lo) do
      throw (IO.userError "batch partition")
    cache ← replayBatch rows t[2]! lo hi cache
    prev := some hi
  IO.println "R13 persistent complete"

end Berstein.HazelAuxPersistentReplayR13

def main (args : List String) : IO Unit := Berstein.HazelAuxPersistentReplayR13.run args
