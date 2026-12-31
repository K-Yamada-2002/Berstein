import HazelLongRecursiveCached19
import HazelBranchPackIO19

namespace Berstein.HazelProtectLongReplayExtended19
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

def run (args : List String) : IO Unit := do
  let [rowPath,chartPath,firstPath,flagPath,tracePath,jobPath,limitText,partsText] := args |
    throw (IO.userError "usage: rows chart first19 full-flags recursive.trace jobs limit parts")
  let limit ← liftE (parseNat limitText)
  let parts ← liftE (parseNat partsText)
  unless 1≤parts && parts≤128 do throw (IO.userError "shape mesh bounds")
  unless 8≤limit && limit≤16 do throw (IO.userError "combined digit limit")
  let rows ← liftE (parseRows (← IO.FS.readFile rowPath))
  let cuts ← liftE (readCutData (← IO.FS.readFile chartPath))
  let flags ← readFlags flagPath
  let bytes ← readGrid firstPath
  let grid : RankGrid := gridRank bytes
  let f ← IO.FS.Handle.mk tracePath .read
  let mut line ← f.getLine
  let mut accepted : Std.HashSet JobKey := {}
  let mut nA := 0
  let mut nJ := 0
  let mut counts : Counts := {}
  let mut control := false
  let mut roots : Std.HashSet JobKey := {}
  repeat
    if line.isEmpty then break
    let header := line.trimAscii.toString
    let (id,z,rank,duties) ← liftE (parseJob header)
    let key := jobKey id z rank duties
    unless !accepted.contains key && grid id z=rank && atomIn (rows[id]?.getD []) z do
      throw (IO.userError s!"wrong job identity/atom rank {id} {z} {rank}")
    let row := canonicalRow rows id
    let ps := prune row rank duties
    line ← f.getLine
    if header.startsWith "A " then
      unless ps.isEmpty do throw (IO.userError "false rank discharge")
      nA := nA+1
    else
      unless !ps.isEmpty do throw (IO.userError "empty J duty list")
      let mut lines : Array String := #[]
      while !line.isEmpty && !line.startsWith "J " && !line.startsWith "A " do
        lines := lines.push line.trimAsciiEnd.toString
        line ← f.getLine
      let k : Int := (id%419:Int)-419
      let target : List Band := [((z:Rat)/208,((z+1:Nat):Rat)/208)]
      let (j,box,c,tree) ← liftE (readProof parts row cuts lines 0 target {})
      unless box==⟨0,parts,0,parts,k*64,(k+1)*64⟩ && realBox parts row cuts box==canonicalBox row id &&
        j=lines.size do throw (IO.userError "recursive root mismatch")
      let direct : JobKey → Bool := fun (id,z,r,ps) =>
        id<rowCount && z<208 && r=grid id z && 0<r &&
        (prune (canonicalRow rows id) r (ps.map (fun (side,w) => ⟨side,w⟩))).isEmpty
      let acc := fun key => accepted.contains key || direct key
      unless (cachedLongRecTree limit grid acc flags row rank ps (canonicalBox row id) target tree {}).1 do
        throw (IO.userError s!"recursive tree rejected {id} {z} rank {rank}")
      if !control && !(cachedLongRecTree limit grid direct flags row rank ps (canonicalBox row id) target tree {}).1 then
        control := true
        IO.eprintln s!"missing-child negative control rejected at {id} {z}"
      counts := ⟨counts.rows+1,counts.boxes+c.boxes,counts.donors+c.donors,counts.leaves+c.leaves,counts.splits+c.splits⟩
      nJ := nJ+1
      if nJ%20=0 then IO.eprintln s!"checked {nJ} trees and {nA} rank discharges"
    accepted := accepted.insert key
  let g ← IO.FS.Handle.mk jobPath .read
  repeat
    let jobLine ← g.getLine
    if jobLine.isEmpty then break
    let t := parseTokens jobLine.trimAscii.toString
    let id ← liftE (parseNat t[0]!)
    let z ← liftE (parseNat t[1]!)
    let n ← liftE (parseNat t[2]!)
    let rank := grid id z
    let (_,_,_,ps) ← liftE (parseJob (s!"J {id} {z} {rank} {n} "++String.intercalate " " (t.toList.drop 3)))
    let key := jobKey id z rank ps
    unless accepted.contains key do throw (IO.userError s!"requested root not accepted {id} {z}")
    roots := roots.insert key
  unless control && 0<roots.size do throw (IO.userError "no recursion control or roots")
  IO.println s!"accepted {roots.size} requested protected roots; {nJ} checked trees, {nA} explicit rank discharges (others checked on demand), {repr counts}; no inverse repair replay"
end Berstein.HazelProtectLongReplayExtended19

def main := Berstein.HazelProtectLongReplayExtended19.run
