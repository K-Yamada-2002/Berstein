import AdaptiveBudCoverTree
import HazelWordGeometry

namespace Berstein.AdaptiveHazelTraceCheck

open Berstein.AdaptiveHazelPacket
open Berstein.AdaptiveBudCoverTree

structure RowData where
  i : Nat
  j : Nat
  sign : Bool
  rows : Array (List (Nat × Nat))

structure TraceDonor where
  left : List Nat
  right : List Nat
  i : Nat
  j : Nat
  first : Int
  last : Int
  band : Nat × Nat
  deriving Inhabited

def tableCheck (row : RowData) (d : TraceDonor) (k : Int) : Bool :=
  let parity := ((if row.sign then 1 else 0) + d.left.length+d.right.length)%2
  let flip := (d.left.length % 2 + if parity = 1 ∧ k ≥ 0 then 1 else 0)%2 = 1
  (row.rows[rowId k d.i d.j parity]?.getD []).any (fun (u,v) =>
    if flip then 208-v ≤ d.band.1 && d.band.2 ≤ 208-u
    else u ≤ d.band.1 && d.band.2 ≤ v)

def checkDonor (row : RowData) (box : Box) (don : Donated TraceDonor) : Bool :=
  let d := don.certificate
  let (x0,x1,w) := axisAt row.i d.left d.i box.left
  let (y0,y1,t) := axisAt row.j d.right d.j box.right
  let z0 := if row.sign then reflect y1 else y0
  let z1 := if row.sign then reflect y0 else y1
  let lo := box.ratio.1*t.1/w.2
  let hi := box.ratio.2*t.2/w.1
  let a := knot x1 d.band.1 true
  let b := knot z1 d.band.1 true
  let c := knot x0 d.band.2 false
  let e := knot z0 d.band.2 false
  row.i < 42 && row.j < 42 && d.i < 42 && d.j < 42 &&
  legal row.i d.left d.i && legal row.j d.right d.j &&
  axisCheck row.i d.left d.i && axisCheck row.j d.right d.j &&
  0 ≤ box.left.1 && box.left.1 ≤ box.left.2 &&
  0 ≤ box.right.1 && box.right.1 ≤ box.right.2 &&
  0 ≤ box.ratio.1 && box.ratio.1 ≤ box.ratio.2 &&
  decide (0 < d.left.length+d.right.length ∨ d.i ≠ row.i ∨ d.j ≠ row.j) &&
  d.left.length+d.right.length ≤ 8 &&
  0 ≤ d.band.1 && d.band.1 < d.band.2 && d.band.2 ≤ 208 &&
  0 < w.1 && w.1 ≤ w.2 && 0 < t.1 && t.1 ≤ t.2 &&
  -419 ≤ d.first && d.first ≤ d.last && d.last < 419 &&
  cut d.first ≤ lo && hi ≤ cut (d.last+1) &&
  (List.range (d.last-d.first+1).toNat).all (fun k => tableCheck row d (d.first+k)) &&
  mix a b box.ratio.1 ≤ don.band.1 && mix a b box.ratio.2 ≤ don.band.1 &&
  don.band.2 ≤ mix c e box.ratio.1 && don.band.2 ≤ mix c e box.ratio.2 &&
  don.band.1 < don.band.2

/-- Empty words with unchanged states cannot be used as a free loop,
regardless of the proposed numerical bounds. -/
theorem checkDonor_noop_rejected {row : RowData} {box : Box}
    {don : Donated TraceDonor}
    (hl : don.certificate.left = []) (hr : don.certificate.right = [])
    (hi : don.certificate.i = row.i) (hj : don.certificate.j = row.j) :
    checkDonor row box don = false := by
  unfold checkDonor
  simp [hl,hr,hi,hj]

#print axioms checkDonor_noop_rejected

-- No native-decide claim: this is an executable arithmetic check.
-- The separate HazelTraceSound gives its real semantics.
def parseTokens (s : String) : Array String :=
  ((s.splitOn " ").filter (· != "")).toArray

def parseInt (s : String) : Except String Int :=
  match s.toInt? with | some x => pure x | none => throw ("bad int: "++s)

def parseNat (s : String) : Except String Nat :=
  match s.toNat? with | some x => pure x | none => throw ("bad nat: "++s)

def parseWord (s : String) : Except String (List Nat) :=
  if s = "-" then pure [] else s.toList.mapM (fun c => parseNat (String.singleton c))

def validRows (rows : Array (List (Nat × Nat))) : Bool :=
  (List.range rows.size).all (fun i =>
    (rows[i]?.getD []).all (fun p => p.1 < p.2 && p.2 ≤ 208))

def rootRowCheck (rows : Array (List (Nat × Nat))) : Bool :=
  rows[62405]? = some [(1,3),(4,10),(11,12),(19,20),(22,199),(203,207)]

def parseRows (s : String) : Except String (Array (List (Nat × Nat))) := do
  let lines := (s.splitOn "\n").toArray
  let mut out := #[]
  for line in lines do
    if out.size = 1478232 then
      if line != "" then throw "extra rows"
    else
      let t := parseTokens line
      if t.size % 2 != 0 then throw "odd row"
      let mut row := []
      for k in List.range (t.size/2) do
        let a ← parseNat t[2*k]!
        let b ← parseNat t[2*k+1]!
        if !(a < b && b ≤ 208) then throw "invalid band"
        row := (a,b)::row
      out := out.push row.reverse
  if out.size != 1478232 then throw "wrong row count"
  if !validRows out then throw "invalid fixed rows"
  if !rootRowCheck out then throw "invalid root row"
  pure out

def readDonor (t : Array String) : Except String (Donated TraceDonor) := do
  if t.size != 11 || t[0]! != "D" then throw "bad donor"
  let l ← parseWord t[1]!
  let r ← parseWord t[2]!
  let i ← parseNat t[3]!
  let j ← parseNat t[4]!
  let first ← parseInt t[5]!
  let last ← parseInt t[6]!
  let a ← parseNat t[7]!
  let b ← parseNat t[8]!
  let lo ← parseInt t[9]!
  let hi ← parseInt t[10]!
  pure ⟨((lo:Rat)/(208*Q),(hi:Rat)/(208*Q)),⟨l,r,i,j,first,last,(a,b)⟩⟩

def readCutData (s : String) : Except String (Array Rat) := do
  let lines := (s.splitOn "\n").toArray
  let raw := parseTokens lines[43]!
  if raw.size != 26817 then throw "wrong knot count"
  let vals ← raw.mapM (fun t => do let x ← parseNat t; pure ((x:Rat)/Q))
  for j in List.range 26816 do
    if !(0 < vals[j]! && vals[j]! < vals[j+1]!) then throw "unordered knots"
  if vals[26816]! != 1 then throw "bad last knot"
  for j in List.range 420 do
    if vals[j*64]! != cut ((j:Int)-419) then throw "coarse cut mismatch"
  pure vals

def shapePart (parts i k : Nat) : Rat :=
  let s := sides[i]!.shape
  -- original shape endpoints are integral in units Q
  s.1 + (((((s.2-s.1)*Q).floor * (k:Int))/(parts:Int) : Int):Rat)/Q

structure IntBox where
  xa : Nat
  xb : Nat
  ya : Nat
  yb : Nat
  ka : Int
  kb : Int
  deriving DecidableEq, BEq, Inhabited

def readBox (parts : Nat) (row : RowData) (t : Array String) : Except String IntBox := do
  if t.size < 10 || (t.size-10)%2 != 0 || t[0]! != "B" then throw "bad box"
  if (← parseNat t[1]!) != row.i || (← parseNat t[2]!) != row.j ||
    (← parseNat t[3]!) != (if row.sign then 1 else 0) then throw "box state"
  let xa ← parseNat t[4]!
  let xb ← parseNat t[5]!
  let ya ← parseNat t[6]!
  let yb ← parseNat t[7]!
  let ka ← parseInt t[8]!
  let kb ← parseInt t[9]!
  if !(xa < xb && xb ≤ parts && ya < yb && yb ≤ parts && -26816 ≤ ka && ka < kb && kb ≤ 0) then
    throw "box domain"
  pure ⟨xa,xb,ya,yb,ka,kb⟩

def realBox (parts : Nat) (row : RowData) (cuts : Array Rat) (b : IntBox) : Box :=
  ⟨(shapePart parts row.i b.xa,shapePart parts row.i b.xb),(shapePart parts row.j b.ya,shapePart parts row.j b.yb),
    (cuts[(26816+b.ka).toNat]!,cuts[(26816+b.kb).toNat]!)⟩

def readNeed (t : Array String) : Except String (List Band) := do
  let mut need := []
  for k in List.range ((t.size-10)/2) do
    let a ← parseInt t[10+2*k]!
    let b ← parseInt t[11+2*k]!
    if !(a < b) then throw "bad need"
    need := ((a:Rat)/(208*Q),(b:Rat)/(208*Q))::need
  pure need.reverse

def partition (p a b : IntBox) : Bool :=
  (a.xa = p.xa && b.xb = p.xb && a.xb = b.xa &&
    a.ya = p.ya && a.yb = p.yb && b.ya = p.ya && b.yb = p.yb &&
    a.ka = p.ka && a.kb = p.kb && b.ka = p.ka && b.kb = p.kb) ||
  (a.ya = p.ya && b.yb = p.yb && a.yb = b.ya &&
    a.xa = p.xa && a.xb = p.xb && b.xa = p.xa && b.xb = p.xb &&
    a.ka = p.ka && a.kb = p.kb && b.ka = p.ka && b.kb = p.kb) ||
  (a.ka = p.ka && b.kb = p.kb && a.kb = b.ka &&
    a.xa = p.xa && a.xb = p.xb && b.xa = p.xa && b.xb = p.xb &&
    a.ya = p.ya && a.yb = p.yb && b.ya = p.ya && b.yb = p.yb)

structure Counts where
  rows : Nat := 0
  boxes : Nat := 0
  donors : Nat := 0
  leaves : Nat := 0
  splits : Nat := 0
  deriving Inhabited, Repr

partial def readProof (parts : Nat) (row : RowData) (cuts : Array Rat) (lines : Array String)
    (pos : Nat) (need : List Band) (counts : Counts) : Except String (Nat × IntBox × Counts × CoverTree TraceDonor) := do
  if pos ≥ lines.size then throw "trace EOF"
  let t := parseTokens lines[pos]!
  let box ← readBox parts row t
  let got ← readNeed t
  if got != need then throw "residual mismatch"
  let mut counts := {counts with boxes := counts.boxes+1}
  let mut k := pos+1
  let mut rem := need
  let mut ds : List (Donated TraceDonor) := []
  while k < lines.size && lines[k]!.startsWith "D " do
    let d ← readDonor (parseTokens lines[k]!)
    rem := erase rem d.band
    ds := d::ds
    k := k+1
    counts := {counts with donors := counts.donors+1}
  if k ≥ lines.size then throw "missing box ending"
  if lines[k]! = "E" then
    if !rem.isEmpty then throw "uncovered leaf"
    pure (k+1,box,{counts with leaves := counts.leaves+1},.leaf ds.reverse)
  else if lines[k]! = "S" then
    if rem.isEmpty then throw "empty split"
    let (k1,a,counts1,lTree) ← readProof parts row cuts lines (k+1) rem counts
    let (k2,b,counts2,rTree) ← readProof parts row cuts lines k1 rem counts1
    if !partition box a b then throw "bad closed partition"
    let (ax,split) := if a.xb < box.xb then (Axis.left,shapePart parts row.i a.xb)
      else if a.yb < box.yb then (Axis.right,shapePart parts row.j a.yb)
      else (Axis.ratio,cuts[(26816+a.kb).toNat]!)
    if splitBox (realBox parts row cuts box) ax split ≠ (realBox parts row cuts a,realBox parts row cuts b) then
      throw "rational partition"
    pure (k2,box,{counts2 with splits := counts2.splits+1},.split ds.reverse ax split lTree rTree)
  else throw "bad box ending"

def canonicalRow (rows : Array (List (Nat × Nat))) (id : Nat) : RowData :=
  let g := id/419
  ⟨g/2/42,g/2%42,g%2=1,rows⟩

def canonicalBox (row : RowData) (id : Nat) : Box :=
  let k : Int := (id%419:Int)-419
  ⟨sides[row.i]!.shape,sides[row.j]!.shape,(cut k,cut (k+1))⟩

def canonicalNeed (rows : Array (List (Nat × Nat))) (id : Nat) : List Band :=
  (rows[id]?.getD []).map fun (a,b) => ((a:Rat)/208,(b:Rat)/208)

def checkAll (rows : Array (List (Nat × Nat))) (certs : Array (CoverTree TraceDonor)) : Bool :=
  rows.size = 1478232 && certs.size = 1478232 && validRows rows &&
  (List.range rows.size).all (fun id =>
    match certs[id]? with
    | none => false
    | some tree =>
      let row := canonicalRow rows id
      Berstein.AdaptiveBudCoverTree.check (checkDonor row) (canonicalBox row id)
        (canonicalNeed rows id) tree)

def replaySelected (parts : Nat) (rows : Array (List (Nat × Nat))) (cuts : Array Rat)
    (lines : Array String) (ids : List Nat) : Except String Counts := do
  let mut pos := 0
  let mut counts : Counts := {}
  for id in ids do
    unless id < 1478232 && !(rows[id]?.getD []).isEmpty do throw "invalid demanded row"
    let t := parseTokens lines[pos]!
    if t.size != 2 || t[0]! != "R" || (← parseNat t[1]!) != id then throw "row identity"
    let k : Int := (id%419:Int)-419
    let row := canonicalRow rows id
    let target := canonicalNeed rows id
    let (j,box,c,tree) ← readProof parts row cuts lines (pos+1) target counts
    if box != ⟨0,parts,0,parts,k*64,(k+1)*64⟩ then throw "root box"
    if realBox parts row cuts box ≠ canonicalBox row id then throw "canonical root mismatch"
    unless Berstein.AdaptiveBudCoverTree.check (checkDonor row)
        (canonicalBox row id) target tree do throw "sound row checker rejected"
    counts := {c with rows := c.rows+1}
    pos := j
  if pos+1 != lines.size || lines[pos]! != "" then throw "trailing trace"
  pure counts

end Berstein.AdaptiveHazelTraceCheck

open Berstein.AdaptiveHazelTraceCheck in
def runTrace (args : List String) : IO UInt32 := do
  match args with
  | [r,c,t,idsPath,partsText] =>
    let rows ← IO.FS.readFile r
    let cuts ← IO.FS.readFile c
    let trace ← IO.FS.readFile t
    let ids ← IO.FS.readFile idsPath
    let result : Except String Counts := do
      let parts ← parseNat partsText
      unless 1 ≤ parts && parts ≤ 128 do throw "shape parts"
      let rs ← parseRows rows
      let cs ← readCutData cuts
      let selected ← ((ids.splitOn "\n").filter (· != "")).mapM parseNat
      replaySelected parts rs cs (trace.splitOn "\n").toArray selected
    match result with
    | .error e => IO.eprintln e; return 2
    | .ok counts => IO.println (repr counts); return 0
  | _ => IO.eprintln "usage: rows chart trace ids shape_parts"; return 2
