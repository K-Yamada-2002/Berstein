import HazelLongRecursiveCached19
import HazelBranchPackIO19

namespace Berstein.HazelProtectLocalParts19
open Berstein.HazelProtectRecursive19 Berstein.HazelProtectOne19 Berstein.HazelDuties35
open Berstein.AdaptiveHazelTraceCheck Berstein.AdaptiveHazelPacket
open Berstein.HazelBranch19 Berstein.HazelBranchPackIO19
open Berstein.AdaptiveBudCoverTree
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

def parseJob (line : String) : Except String (Nat × Nat × Nat × List Duty) := do
  let t := parseTokens line
  unless t.size≥5 && (t[0]! == "J" || t[0]! == "A") do throw "bad job header"
  let id ← parseNat t[1]!
  let z ← parseNat t[2]!
  let rank ← parseNat t[3]!
  let n ← parseNat t[4]!
  unless id<rowCount && z<208 && 0<rank && rank≤19 && 0<n && t.size=5+2*n do
    throw "job identity"
  let mut duties : List Duty := []
  for k in List.range n do
    let side ← parseNat t[5+2*k]!
    let w := t[6+2*k]!.toList.map (fun c => c.toNat-'0'.toNat)
    unless side≤1 && !w.isEmpty && w.all (fun d => 1≤d && d≤3) do throw "job duty"
    duties := ⟨side=1,w⟩::duties
  pure (id,z,rank,duties.reverse)

/-- Dense first-rank atom map, independently read from every first-band
record, with duplicate atoms rejected. Zero is absent/unmonitored; the
ordinary row check still has to accept that donation. -/
def readGrid (path : String) : IO ByteArray := do
  let size := rowCount*208
  let mut data := ByteArray.emptyWithCapacity size
  for _ in [:size] do data := data.push 0
  let f ← IO.FS.Handle.mk path .read
  let mut previous : Option (Nat × Nat) := none
  let mut records := 0
  let mut atoms := 0
  repeat
    let raw ← f.getLine
    if raw.isEmpty then break
    let (r,id,runs) ← liftE (parseFirstLine raw.trimAscii.toString)
    if let some (p,i) := previous then
      unless p < r || (p=r && i < id) do throw (IO.userError "unordered rank record")
    previous := some (r,id)
    records := records+1
    for (a,b) in runs do
      for k in [:b-a] do
        let n := id*208+a+k
        unless data[n]! = 0 do throw (IO.userError "duplicate atom")
        data := data.set! n r.toUInt8
        atoms := atoms+1
  unless records=5945479 && atoms=194286030 do throw (IO.userError "wrong rank grid counts")
  IO.eprintln s!"rank grid: {records} first records, {atoms} distinct atoms"
  pure data

def gridRank (data : ByteArray) (id z : Nat) : Nat :=
  let r := data[id*208+z]!.toNat
  if r=0 then 19 else r

def localHeader (parts : Nat) (line : String) (arrivalLines : Array String) (expected : Std.HashMap Nat String) :
    Except String (Nat × Nat × Nat × Nat × IntBox × Band × List Duty) := do
  let t := parseTokens line
  unless t.size≥14 && t[0]! == "L" do throw "local header"
  let ns ← (t.toList.drop 1 |>.take 13).mapM parseInt
  let n := ns.toArray
  let ord := n[0]!.toNat
  let id := n[1]!.toNat
  let z := n[2]!.toNat
  let rank := n[3]!.toNat
  let box : IntBox := ⟨n[4]!.toNat,n[5]!.toNat,n[6]!.toNat,n[7]!.toNat,n[8]!,n[9]!⟩
  let QD : Rat := 208*1099511627776
  let band : Band := ((n[10]!:Rat)/QD,(n[11]!:Rat)/QD)
  let nd := n[12]!.toNat
  unless 0<ord && ord≤arrivalLines.size && id<rowCount && z<208 && 0<rank && rank≤19 &&
    box.xa≤box.xb && box.xb≤parts && box.ya≤box.yb && box.yb≤parts &&
    0<nd && t.size=14+2*nd && band.1<band.2 &&
    (z:Rat)/208≤band.1 && band.2≤((z+1:Nat):Rat)/208 do throw "local identity"
  let some record := expected[ord]? | throw "unexpected local root"
  unless String.intercalate " " (t.toList.drop 1) == record do throw "local header differs from receipt"
  let a := parseTokens arrivalLines[ord-1]!
  unless a.size=40 do throw "outer receipt malformed"
  let as ← (a.toList.take 38).mapM parseInt
  let a := as.toArray
  let sw := a[24]! != 0
  let flip := a[25]! != 0
  let zz := if flip then 207-a[0]! else a[0]!
  let (rowI,rowJ) := if sw then (a[29]!.toNat,a[27]!.toNat) else (a[27]!.toNat,a[29]!.toNat)
  let g := id/419
  -- Check all copied shape, bin and height endpoints against the
  -- corresponding independently accepted outer arrival receipt.
  unless (z:Int)=zz && (id%419:Int)-419=a[21]! &&
    g/2/42=rowI && g/2%42=rowJ &&
    n[4]! = a[34]! && n[5]! = a[35]! && n[6]! = a[36]! && n[7]! = a[37]! &&
    n[8]! = a[22]! && n[9]! = a[23]! && n[10]! = a[3]! && n[11]! = a[4]! do
    throw "local box not the measured arrival"
  let mut ps : List Duty := []
  for i in List.range nd do
    let side ← parseNat t[14+2*i]!
    let w := t[15+2*i]!.toList.map (fun c => c.toNat-'0'.toNat)
    unless side≤1 && !w.isEmpty && w.all (fun d => 1≤d && d≤3) do throw "local duty"
    ps := ⟨side=1,w⟩::ps
  pure (ord,id,z,rank,box,band,ps.reverse)

def run (args : List String) : IO Unit := do
  let [rowPath,chartPath,firstPath,flagPath,tracePath,jobPath,arrivalPath,partsText,limitText,arrivalCountText,jobCountText] := args |
    throw (IO.userError "usage rows chart first19 full-flags trace local-jobs local-arrivals parts limit arrival-count job-count")
  let parts ← liftE (parseNat partsText)
  let limit ← liftE (parseNat limitText)
  let arrivalCount ← liftE (parseNat arrivalCountText)
  let jobCount ← liftE (parseNat jobCountText)
  unless [16,32,64].contains parts && 8≤limit && limit≤16 do throw (IO.userError "parts or limit")
  let rows ← liftE (parseRows (← IO.FS.readFile rowPath))
  let cuts ← liftE (readCutData (← IO.FS.readFile chartPath))
  let flags ← readFlags flagPath
  let bytes ← readGrid firstPath
  let grid : RankGrid := gridRank bytes
  let mut expected : Std.HashMap Nat String := {}
  let localJobs := ((← IO.FS.readFile jobPath).splitOn "\n").filter (· != "")
  for line in localJobs do
    let t := parseTokens line
    let ord ← liftE (parseNat t[0]!)
    unless !expected.contains ord do throw (IO.userError "duplicate requested local job")
    expected := expected.insert ord (String.intercalate " " t.toList)
  let arrivals := (((← IO.FS.readFile arrivalPath).splitOn "\n").filter (· != "")).toArray
  unless arrivals.size=arrivalCount && expected.size=jobCount do throw (IO.userError "outer receipt census")
  let f ← IO.FS.Handle.mk tracePath .read
  let mut line ← f.getLine
  let mut accepted : Std.HashSet JobKey := {}
  let mut acceptedLocal : Std.HashSet Nat := {}
  let mut counts : Counts := {}
  let mut localCounts : Counts := {}
  let mut control := false
  repeat
    if line.isEmpty then break
    let header := line.trimAscii.toString
    let isLocal := header.startsWith "L "
    let (ord,id,z,rank,expectedBox,band,duties) ←
      if isLocal then liftE (localHeader parts header arrivals expected)
      else do
        let (id,z,rank,ps) ← liftE (parseJob header)
        let k : Int := (id%419:Int)-419
        pure (0,id,z,rank,⟨0,parts,0,parts,k*64,(k+1)*64⟩,
          ((z:Rat)/208,((z+1:Nat):Rat)/208),ps)
    let key := jobKey id z rank duties
    unless (if isLocal then !acceptedLocal.contains ord else !accepted.contains key) &&
      grid id z=rank && atomIn (rows[id]?.getD []) z do
      throw (IO.userError s!"wrong local/child identity {id} {z} {rank}")
    let row := canonicalRow rows id
    let ps := if isLocal then duties else prune row rank duties
    unless !ps.isEmpty do throw (IO.userError "unexpected empty job")
    let mut lines : Array String := #[]
    line ← f.getLine
    while !line.isEmpty && !line.startsWith "J " && !line.startsWith "L " do
      lines := lines.push line.trimAsciiEnd.toString
      line ← f.getLine
    let (j,box,c,tree) ← liftE (readProof parts row cuts lines 0 [band] {})
    unless box==expectedBox && j=lines.size do throw (IO.userError "subset root mismatch")
    let real := realBox parts row cuts box
    let direct : JobKey → Bool := fun (id,z,r,ps) =>
      id<rowCount && z<208 && r=grid id z && 0<r &&
      (prune (canonicalRow rows id) r (ps.map (fun (side,w) => ⟨side,w⟩))).isEmpty
    let acc := fun key => accepted.contains key || direct key
    unless (cachedLongRecTree limit grid acc flags row rank ps real [band] tree {}).1 do
      throw (IO.userError s!"local tree rejected {ord} {id} {z} rank {rank}")
    if !control && !(cachedLongRecTree limit grid direct flags row rank ps real [band] tree {}).1 then
      control := true
      IO.eprintln "missing-child negative control rejected"
    if isLocal then
      acceptedLocal := acceptedLocal.insert ord
      localCounts := ⟨localCounts.rows+1,localCounts.boxes+c.boxes,localCounts.donors+c.donors,localCounts.leaves+c.leaves,localCounts.splits+c.splits⟩
      IO.eprintln s!"local receipt {ord} accepted; {acceptedLocal.size} local roots"
    else
      accepted := accepted.insert key
      counts := ⟨counts.rows+1,counts.boxes+c.boxes,counts.donors+c.donors,counts.leaves+c.leaves,counts.splits+c.splits⟩
  unless control && acceptedLocal.size=expected.size do
    throw (IO.userError s!"local receipt coverage incomplete: {acceptedLocal.size}/{expected.size}")
  IO.println s!"every {acceptedLocal.size} successful arrival-subbox protection and {accepted.size} child jobs accepted; local {repr localCounts}, child {repr counts}; not the full inverse cover"
end Berstein.HazelProtectLocalParts19

def main := Berstein.HazelProtectLocalParts19.run
