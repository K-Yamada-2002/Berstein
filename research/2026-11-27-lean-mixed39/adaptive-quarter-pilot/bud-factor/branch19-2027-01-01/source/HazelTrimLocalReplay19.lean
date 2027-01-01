import HazelLiveNeed19
import HazelBranchPackIO19
import HazelHybridLong19
import HazelFineHybrid19
import HazelMixedCover19
import HazelRootedCover19
import HazelStateCover19
import HazelTrimmedStateCover19

/-! Streaming first-rank replay: the root target is exactly the
parsed newly earned bands of (rank,id), the supply table is the
ordinary table plus the cumulative lower-rank masks, and a donor
retains the rank-dependent length cap. All acceptance is through
the pure capped checker (or its proven equivalent geometry cache). -/
namespace Berstein.HazelTrimLocalReplay19
open Berstein.HazelTrimmedStateCover19 Berstein.HazelStateCover19 Berstein.HazelRootedCover19 Berstein.HazelRootedShape19 Berstein.HazelMixedCover19 Berstein.HazelFineHybrid19 Berstein.HazelBranch19 Berstein.AdaptiveHazelTraceCheck
open Berstein.HazelHybridSafe19 Berstein.HazelHybridLong19 Berstein.HazelDuties35 Berstein.HazelProtectOne19
open Berstein.AdaptiveHazelPacket Berstein.AdaptiveBudCoverTree
open Berstein.HazelBranchPackIO19 (liftE readPackAt)

def readFlags (path : String) : IO Flags := do
  let f ← IO.FS.Handle.mk path .read
  let hdr ← f.getLine
  let ns ← liftE (((hdr.trimAscii.toString.splitOn " ").filter (· != "")).mapM parseNat)
  unless ns.toArray==masks do throw (IO.userError "flag mask")
  let mut flags : Flags := Array.replicate rowCount []
  let mut n := 0
  repeat
    let raw ← f.getLine
    if raw.isEmpty then break
    let [id,z,side,s,origin,w] := (raw.trimAscii.toString.splitOn " ").filter (· != "") |
      throw (IO.userError "flag record")
    let id ← liftE (parseNat id)
    let z ← liftE (parseNat z)
    let side ← liftE (parseNat side)
    let s ← liftE (parseNat s)
    let origin ← liftE (parseNat origin)
    unless id<rowCount && z<208 && side≤1 && s≤6 do throw (IO.userError "bad flag")
    let w := if w="-" then [] else w.toList.map (fun c => c.toNat-'0'.toNat)
    unless w.all (fun d => 1≤d && d≤3) do throw (IO.userError "flag digits")
    let flag : Flag := ⟨z,side=1,s,origin,w⟩
    unless !(flags[id]!.contains flag) do throw (IO.userError "duplicate flag")
    flags := flags.modify id (fun fs => flag::fs)
    n := n+1
  unless n=106158 do throw (IO.userError "expected all 106158 flags")
  pure flags

def readBank (path : String) : IO Bank := do
  let mut bank : Bank := Array.replicate rowCount []
  let f ← IO.FS.Handle.mk path .read
  let mut count := 0
  repeat
    let l ← f.getLine
    if l.isEmpty then break
    let t := parseTokens l.trimAscii.toString
    unless t.size≥5 do throw (IO.userError "bank record")
    let id ← liftE (parseNat t[0]!)
    let z ← liftE (parseNat t[1]!)
    let n ← liftE (parseNat t[2]!)
    unless id<rowCount && z<208 && 0<n && t.size=3+2*n &&
      !(bank[id]!.any fun e => e.1=z) do throw (IO.userError "invalid bank identity")
    let mut ps : List Duty := []
    for k in [:n] do
      let side ← liftE (parseNat t[3+2*k]!)
      let w := t[4+2*k]!.toList.map (fun c => c.toNat-'0'.toNat)
      unless side≤1 && !w.isEmpty && w.all (fun d => 1≤d && d≤3) do
        throw (IO.userError "bank duty")
      ps := ⟨side=1,w⟩ :: ps
    bank := bank.modify id (fun es => (z,ps.reverse)::es)
    count := count+1
  unless count=4498 do throw (IO.userError "bank root count")
  pure bank

def strictlyIncreasing : List Nat → Bool
  | a::b::rest => a < b && strictlyIncreasing (b::rest)
  | _ => true

def parseIds (s : String) : Except String (List Nat) :=
  ((s.splitOn "\n").filter (· != "")).mapM parseNat

def readRow (file : IO.FS.Handle) (first : String) : IO (Array String × String) := do
  let mut lines := #[first]
  repeat
    let raw ← file.getLine
    if raw.isEmpty then return (lines,"")
    let line := raw.trimAsciiEnd.toString
    if line.startsWith "R " then return (lines,line)
    lines := lines.push line
  return (lines,"")

def fineQ : Rat := 2^52

def readDonorFine (t : Array String) : Except String (Donated TraceDonor) := do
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
  pure ⟨((lo:Rat)/(208*fineQ),(hi:Rat)/(208*fineQ)),⟨l,r,i,j,first,last,(a,b)⟩⟩

def readNeedFine (t : Array String) : Except String (List Band) := do
  let mut need := []
  for k in List.range ((t.size-10)/2) do
    let a ← parseInt t[10+2*k]!
    let b ← parseInt t[11+2*k]!
    if !(a < b) then throw "bad need"
    need := ((a:Rat)/(208*fineQ),(b:Rat)/(208*fineQ))::need
  pure need.reverse

def fineShapePart (parts i k : Nat) : Rat :=
  let s := sides[i]!.shape
  -- original shape endpoints are integral in units Q
  s.1 + (((((s.2-s.1)*fineQ).floor * (k:Int))/(parts:Int) : Int):Rat)/fineQ

def readRefinedBox (parts factor : Nat) (row : RowData) (t : Array String) : Except String IntBox := do
  if t.size < 10 || (t.size-10)%2 != 0 || t[0]! != "B" then throw "bad box"
  if (← parseNat t[1]!) != row.i || (← parseNat t[2]!) != row.j ||
    (← parseNat t[3]!) != (if row.sign then 1 else 0) then throw "box state"
  let xa ← parseNat t[4]!
  let xb ← parseNat t[5]!
  let ya ← parseNat t[6]!
  let yb ← parseNat t[7]!
  let ka ← parseInt t[8]!
  let kb ← parseInt t[9]!
  if !(xa < xb && xb ≤ parts && ya < yb && yb ≤ parts && -(26816*factor:Int) ≤ ka && ka < kb && kb ≤ 0) then
    throw "box domain"
  pure ⟨xa,xb,ya,yb,ka,kb⟩

def refinedCut (factor : Nat) (cuts : Array Rat) (k : Int) : Rat :=
  let i := ((26816*factor:Int)+k).toNat
  let j := i/factor
  let rem := i%factor
  let a := cuts[j]!
  if rem=0 then a else
    let b := cuts[j+1]!
    a+((((((b-a)*fineQ).floor * (rem:Int))/(factor:Int)):Int):Rat)/fineQ

def realRefinedBox (parts factor : Nat) (row : RowData) (cuts : Array Rat) (b : IntBox) : Box :=
  ⟨(fineShapePart parts row.i b.xa,fineShapePart parts row.i b.xb),(fineShapePart parts row.j b.ya,fineShapePart parts row.j b.yb),
    (refinedCut factor cuts b.ka,refinedCut factor cuts b.kb)⟩

def readMixedDonor (t : Array String) : Except String (Donated MoveCert) := do
  if t[0]! = "D" then
    let d ← readDonorFine t
    pure ⟨d.band,Sum.inl d.certificate⟩
  else if t[0]! = "P" && t.size=19 then
    let d ← readDonorFine (#["D"] ++ t.extract 1 9 ++ t.extract 17 19)
    let e ← readDonorFine (#["D"] ++ t.extract 9 17 ++ t.extract 17 19)
    pure ⟨d.band,Sum.inr (d.certificate,e.certificate)⟩
  else throw "bad mixed donor"

def readRootedDonor (t : Array String) : Except String (Donated RootedMoveCert) := do
  if t[0]! = "U" && t.size=3 then
    let lo ← parseInt t[1]!
    let hi ← parseInt t[2]!
    unless lo<hi do throw "bad unreachable donation"
    pure ⟨((lo:Rat)/(208*fineQ),(hi:Rat)/(208*fineQ)),Sum.inr ()⟩
  else
    let d ← readMixedDonor t
    pure ⟨d.band,Sum.inl d.certificate⟩

def readStateDonor (t : Array String) : Except String (Donated StateMoveCert) := do
  if t[0]! = "V" && t.size=3 then
    let lo ← parseInt t[1]!
    let hi ← parseInt t[2]!
    unless lo<hi do throw "bad state-unreachable donation"
    pure ⟨((lo:Rat)/(208*fineQ),(hi:Rat)/(208*fineQ)),Sum.inr (Sum.inr ())⟩
  else if t[0]! = "T" || t[0]! = "Q" then
    let old := t.set! 0 (if t[0]! = "T" then "D" else "P")
    let d ← readMixedDonor old
    pure ⟨d.band,Sum.inr (Sum.inl d.certificate)⟩
  else
    let d ← readRootedDonor t
    pure ⟨d.band,Sum.inl d.certificate⟩

def readTrimDonor (t : Array String) : Except String (Donated TrimCert) := do
  if t[0]! = "W" && t.size=3 then
    let lo ← parseInt t[1]!
    let hi ← parseInt t[2]!
    unless lo<hi do throw "bad trim-unreachable donation"
    pure ⟨((lo:Rat)/(208*fineQ),(hi:Rat)/(208*fineQ)),Sum.inr (Sum.inr ())⟩
  else if t[0]! = "K" || t[0]! = "L" then
    let old := t.set! 0 (if t[0]! = "K" then "D" else "P")
    let d ← readMixedDonor old
    pure ⟨d.band,Sum.inr (Sum.inl d.certificate)⟩
  else
    let d ← readStateDonor t
    pure ⟨d.band,Sum.inl d.certificate⟩

partial def readRefinedProof (parts factor : Nat) (row : RowData) (cuts : Array Rat) (lines : Array String)
    (pos : Nat) (need : List Band) (counts : Counts) : Except String (Nat × IntBox × Counts × CoverTree TrimCert) := do
  if pos ≥ lines.size then throw "trace EOF"
  let t := parseTokens lines[pos]!
  let box ← readRefinedBox parts factor row t
  let got ← readNeedFine t
  if got != need then throw "residual mismatch"
  let mut counts := {counts with boxes := counts.boxes+1}
  let mut k := pos+1
  let mut rem := need
  let mut ds : List (Donated TrimCert) := []
  while k < lines.size && (lines[k]!.startsWith "D " || lines[k]!.startsWith "P " || lines[k]!.startsWith "U " || lines[k]!.startsWith "V " || lines[k]!.startsWith "T " || lines[k]!.startsWith "Q " || lines[k]!.startsWith "K " || lines[k]!.startsWith "L " || lines[k]!.startsWith "W ") do
    let d ← readTrimDonor (parseTokens lines[k]!)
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
    let (k1,a,counts1,lTree) ← readRefinedProof parts factor row cuts lines (k+1) rem counts
    let (k2,b,counts2,rTree) ← readRefinedProof parts factor row cuts lines k1 rem counts1
    if !partition box a b then throw "bad closed partition"
    let (ax,split) := if a.xb < box.xb then (Axis.left,fineShapePart parts row.i a.xb)
      else if a.yb < box.yb then (Axis.right,fineShapePart parts row.j a.yb)
      else (Axis.ratio,refinedCut factor cuts a.kb)
    if splitBox (realRefinedBox parts factor row cuts box) ax split ≠ (realRefinedBox parts factor row cuts a,realRefinedBox parts factor row cuts b) then
      throw "rational partition"
    pure (k2,box,{counts2 with splits := counts2.splits+1},.split ds.reverse ax split lTree rTree)
  else throw "bad box ending"

def run (args : List String) : IO Unit := do
  let [r,c,flagPath,bankPath,trace,requestPath,partsText,factorText,mode] := args |
    throw (IO.userError "usage: rows chart flags bank trace requests parts factor")
  let parts ← liftE (parseNat partsText)
  let factor ← liftE (parseNat factorText)
  unless ["local","full"].contains mode && 0<parts && 0<factor && factor≤1048576 do throw (IO.userError "mesh")
  let rows ← liftE (parseRows (← IO.FS.readFile r))
  let cuts ← liftE (readCutData (← IO.FS.readFile c))
  let flags ← readFlags flagPath
  let bank ← readBank bankPath
  let reqs := (← IO.FS.readFile requestPath).trimAscii.toString.splitOn "\n"
  let lines := ((← IO.FS.readFile trace).trimAsciiEnd.toString.splitOn "\n").toArray
  let mut pos := 0
  let mut total : Counts := {}
  for req in reqs do
    let t := parseTokens req
    unless t.size≥11 && (t.size-9)%2=0 do throw (IO.userError "request arity")
    let key ← liftE (parseNat t[0]!)
    let id ← liftE (parseNat t[1]!)
    unless id<rowCount do throw (IO.userError "row identity")
    let row := canonicalRow rows id
    unless !monitoredRow row do throw (IO.userError "not ordinary")
    let rootLine := #["B",toString row.i,toString row.j,if row.sign then "1" else "0"] ++ t.extract 2 8 ++ t.extract 9 t.size
    let requested ← liftE (readRefinedBox parts factor row rootLine)
    let target ← liftE (readNeedFine rootLine)
    let k : Int := (id%419:Int)-419
    unless requested.ka≥k*64*factor && requested.kb≤(k+1)*64*factor &&
      (← liftE (parseNat t[8]!))=target.length do throw (IO.userError "request domain")
    unless lines[pos]! == s!"G {key}" do throw (IO.userError "request key")
    let (next,box,count,tree) ← liftE (readRefinedProof parts factor row cuts lines (pos+1) target {})
    unless box==requested do throw (IO.userError "root box mismatch")
    let real := realRefinedBox parts factor row cuts box
    if mode=="full" then
      unless box==⟨0,parts,0,parts,k*64*factor,(k+1)*64*factor⟩ &&
        real==canonicalBox row id && target==canonicalNeed rows id do
        throw (IO.userError "not the exact canonical full row")
    unless check (trimDonor flags bank row (packMasks (⟨#[],#[]⟩ : RankPack)) 19 20) real target tree do
      throw (IO.userError s!"mixed hybrid local rejected key {key}")
    IO.println s!"LOCAL {key} row {id}: {repr count}"
    pos := next
    total := ⟨total.rows+1,total.boxes+count.boxes,total.donors+count.donors,total.leaves+count.leaves,total.splits+count.splits⟩
  unless pos=lines.size do throw (IO.userError "extra local trace")
  IO.println s!"trimmed stateful ordinary locals: {repr total}"
end Berstein.HazelTrimLocalReplay19

def main (args : List String) : IO Unit := Berstein.HazelTrimLocalReplay19.run args
